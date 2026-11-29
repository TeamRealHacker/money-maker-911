"""🔵 Glorp Countdown: a separated, song-reactive portrait ring field.

This mode is deliberately separate from Escape. Escape is a handful of physical rings; Glorp is the
near-black visualizer shot: fine spaced arcs, a large dark core, an orange/red comet ball, a 960 -> 0
centre countdown and a chorus-sized cascade. ``music_path`` is the source of the energy trace, so the
same scene works with any mp3, wav, m4a, ogg or other FFmpeg-readable audio file.

The simulation uses a small deterministic radial physics model instead of one Pymunk body per ring.
That keeps a large field fast enough for a 60 fps preview and CPU exports while retaining gravity, wall
bounces, rotating gaps, shockwaves and ring destruction.
"""
from __future__ import annotations

import math
import random
from dataclasses import dataclass

import numpy as np

from ..audio import SR, decode
from .merge import Particle, SoundEvent


@dataclass
class Point:
    x: float
    y: float


@dataclass
class Body:
    position: Point
    velocity: Point
    angle: float = 0.0


@dataclass
class Ball:
    body: Body
    radius: float


@dataclass
class GlorpRing:
    index: int
    radius: float
    gap: float
    gap0: float
    spin: float
    angle: float = 0.0
    escaped_vt: float | None = None
    shock_vt: float = -1.0



def _normalised_envelope(data: np.ndarray) -> np.ndarray:
    """Turn a mono song into a compact, smooth 0..1 energy trace.

    RMS gives the vocal / bass body; the absolute frame-to-frame change adds the little beat lift
    that makes the gap waveform breathe. It is intentionally dependency-free beyond numpy.
    """
    if data.size < 2:
        return np.zeros(0, dtype=np.float32)
    chunk = 2048
    n = int(math.ceil(len(data) / chunk))
    padded = np.pad(data.astype(np.float32), (0, n * chunk - len(data)))
    frames = padded.reshape(n, chunk)
    rms = np.sqrt(np.mean(frames * frames, axis=1) + 1e-8)
    change = np.abs(np.diff(np.r_[rms[0], rms]))
    def scale(a: np.ndarray) -> np.ndarray:
        hi = float(np.percentile(a, 92)) if a.size else 1.0
        return np.clip(a / max(1e-5, hi), 0.0, 1.0)
    body = scale(rms)
    onset = scale(change)
    energy = np.clip(body * 0.72 + onset * 0.28, 0.0, 1.0)
    # A tiny moving average avoids a distracting frame-by-frame flicker on quiet recordings.
    if len(energy) > 3:
        kernel = np.array([0.15, 0.35, 0.35, 0.15], dtype=np.float32)
        energy = np.convolve(np.pad(energy, (1, 2), mode="edge"), kernel, mode="valid")
    return energy.astype(np.float32)


def _bass_envelope(data: np.ndarray) -> np.ndarray:
    """Low-frequency energy trace used for the heavier part of the ring pulse."""
    if data.size < 2:
        return np.zeros(0, dtype=np.float32)
    chunk = 2048
    n = int(math.ceil(len(data) / chunk))
    padded = np.pad(data.astype(np.float32), (0, n * chunk - len(data)))
    frames = padded.reshape(n, chunk)
    spectrum = np.abs(np.fft.rfft(frames, axis=1))
    freqs = np.fft.rfftfreq(chunk, 1.0 / SR)
    band = (freqs >= 45.0) & (freqs <= 240.0)
    bass = np.sqrt(np.mean(spectrum[:, band] ** 2, axis=1) + 1e-8)
    hi = float(np.percentile(bass, 92)) if bass.size else 1.0
    return np.clip(bass / max(1e-5, hi), 0.0, 1.0).astype(np.float32)


class GlorpSim:
    """Deterministic dense-ring physics and song timeline."""

    def __init__(self, cfg, seed: int | None = None):
        cfg.clamp()
        self.cfg = cfg
        s = cfg.seed if seed is None else seed
        self.rng = random.Random(s)
        self.fx = random.Random(s * 7919 + 31)
        self.cx = cfg.width / 2
        self.cy = cfg.height * cfg.glorp_center_y
        self.t = 0.0
        self.vt = 0.0
        self.bounces = 0
        self.cleared = 0
        self.finished_at: float | None = None
        self.timed_out = False
        self.shockwaves: list[dict] = []
        self.particles: list[Particle] = []
        self.events: list[SoundEvent] = []
        self.trail: list[tuple[float, float]] = []
        self.heat = 0.0
        self.last_collision_vt = -1.0
        self.last_clear_vt = -1.0
        self.last_shatter = -1

        self.audio_data = np.zeros(0, dtype=np.float32)
        if cfg.music_path:
            self.audio_data = decode(cfg.music_path, max_seconds=180.0)
        self.audio_envelope = _normalised_envelope(self.audio_data)
        self.bass_envelope = _bass_envelope(self.audio_data)
        if self.audio_data.size >= SR and cfg.glorp_follow_song:
            song_seconds = len(self.audio_data) / SR
            base_duration = min(180.0, max(0.5, song_seconds))
        else:
            base_duration = cfg.glorp_duration
        # max_seconds remains the familiar Shorts safety cap. A short explicit value is useful for
        # thumbnails/tests; an uploaded song is still allowed to use its full length up to 180 s.
        cap = 180.0 if (cfg.until_finished or (cfg.glorp_follow_song and self.audio_data.size)) \
            else max(0.5, float(cfg.max_seconds))
        self.duration = min(base_duration, cap)
        self.music_loaded = bool(self.audio_data.size)

        inner, outer = cfg.glorp_inner_radius, cfg.glorp_outer_radius
        n = max(2, int(cfg.glorp_rings))
        spacing = (outer - inner) / max(1, n - 1)
        self.rings: list[GlorpRing] = []
        # The reference is not a random pinwheel: its openings line up into one broad diagonal
        # wedge. Sweep the gap from the outer upper-left toward the inner top, then add only a
        # restrained seeded bend so each ring still feels hand-drawn and audio-reactive.
        opening = math.radians(cfg.glorp_gap_angle_deg)
        spread = math.radians(cfg.glorp_gap_spread_deg)
        wobble = math.radians(cfg.glorp_gap_wobble_deg)
        phase = self.rng.uniform(-math.pi, math.pi)
        for i in range(n):
            radius = outer - i * spacing       # outside first: the cascade reads top-to-centre
            gap = math.radians(max(8.0, cfg.glorp_gap_deg + self.rng.uniform(-cfg.glorp_gap_jitter,
                                                                                cfg.glorp_gap_jitter)))
            u = i / max(1, n - 1)
            bend = wobble * math.sin(phase + u * math.tau * 1.35) * (0.35 + 0.65 * math.sin(math.pi * u))
            gap0 = opening + (0.5 - u) * spread + bend
            direction = -1.0 if cfg.glorp_alternate and i % 2 else 1.0
            spin = math.radians(cfg.glorp_spin * (1.0 + i * cfg.glorp_spin_step)) * direction
            self.rings.append(GlorpRing(i, radius, gap, gap0, spin))

        # The reference places the comet inside the dark countdown core. Keeping it in that
        # contained field makes the 810 readable and prevents it from looking detached from the
        # composition, even though the authored hairline rings extend far beyond the portrait.
        r = cfg.glorp_ball_radius
        a = math.radians(-68.0) + self.rng.uniform(-0.08, 0.08)
        core_safe = self._core_ball_radius()
        start_r = min(core_safe * 0.72, core_safe - r * 1.1)
        start_r = max(self._counter_clear_radius() + r * 1.2, start_r)
        start_r = min(core_safe - r * 1.1, start_r)
        pos = Point(self.cx + math.cos(a) * start_r, self.cy + math.sin(a) * start_r)
        vel = Point(self.rng.uniform(-65.0, 65.0), cfg.glorp_ball_speed)
        self.ball = Ball(Body(pos, vel), r)
        self._next_alive_hint = 0

    def _frame_margin(self) -> float:
        """Safe centre-to-edge padding for the orb, pulse, hairline and a few trail dots."""
        r = self.cfg.glorp_ball_radius
        return max(r * 3.0 + self.cfg.glorp_ring_thickness + 8.0,
                   r * 1.25 + self.cfg.glorp_ring_thickness)

    def _core_ball_radius(self) -> float:
        """Largest safe centre radius while the full ball remains inside the dark core."""
        return max(self.ball.radius * 1.25 if hasattr(self, "ball") else self.cfg.glorp_ball_radius * 1.25,
                   self.cfg.glorp_core_radius - self.cfg.glorp_ball_radius - self.cfg.glorp_ring_thickness)

    def _counter_clear_radius(self) -> float:
        """Keep the comet beside the counter instead of painting over its digits."""
        r = self.ball.radius if hasattr(self, "ball") else self.cfg.glorp_ball_radius
        wanted = self.cfg.glorp_counter_size * 0.92 + r * 0.5
        return min(max(r * 3.5, wanted), self._core_ball_radius() - r * 1.1)

    # ---------- song energy ----------
    def _energy(self, t: float | None = None) -> float:
        t = self.vt if t is None else t
        if self.audio_envelope.size:
            i = min(len(self.audio_envelope) - 1,
                    max(0, int((t / max(0.001, self.duration)) * len(self.audio_envelope))))
            return float(self.audio_envelope[i])
        # A calm fallback still demonstrates the reactive gap rather than looking frozen without a song.
        return float(np.clip(0.42 + 0.24 * math.sin(t * 1.9) + 0.16 * math.sin(t * 6.1 + 1.4), 0.08, 1.0))

    @property
    def audio_energy(self) -> float:
        return self._energy()

    @property
    def audio_bass(self) -> float:
        if self.bass_envelope.size:
            i = min(len(self.bass_envelope) - 1,
                    max(0, int((self.vt / max(0.001, self.duration)) * len(self.bass_envelope))))
            return float(self.bass_envelope[i])
        e = self._energy()
        return max(0.0, min(1.0, e * 0.7 + 0.18 * (1.0 + math.sin(self.vt * 2.2))))

    # ---------- ring / counter helpers ----------
    @property
    def counter(self) -> int:
        return max(0, int(round(self.cfg.glorp_counter_start * (1.0 - self.cleared / max(1, len(self.rings))))))

    @property
    def rings_left(self) -> int:
        return max(0, len(self.rings) - self.cleared)

    def alive_rings(self) -> list[GlorpRing]:
        return [r for r in self.rings if r.escaped_vt is None]

    def _target_cleared(self, f: float) -> int:
        """The authored musical arc: build, chorus cascade, then the quiet final ring."""
        f = max(0.0, min(1.0, f))
        big = self.cfg.glorp_big_drop_at
        if f <= big:
            q = (f / max(0.001, big)) ** 0.86
            return int(len(self.rings) * 0.58 * q)
        chorus_end = min(0.9, big + 0.075)
        if f <= chorus_end:
            q = (f - big) / max(0.001, chorus_end - big)
            q = 1.0 - (1.0 - q) ** 2
            return int(len(self.rings) * (0.58 + 0.39 * q))
        q = (f - chorus_end) / max(0.001, 0.88 - chorus_end)
        return int(len(self.rings) * (0.97 + 0.03 * max(0.0, min(1.0, q))))

    def _gap_delta(self, ring: GlorpRing, angle: float) -> float:
        # pygame.draw.arc uses the opposite sign from atan2(y, x) on a screen surface. Keep the
        # physics in screen coordinates so the ball can only pass through the opening the viewer sees.
        centre = -(ring.gap0 + ring.angle)
        return (angle - centre + math.pi) % (2 * math.pi) - math.pi

    def _in_gap(self, ring: GlorpRing, angle: float, energy: float) -> bool:
        # The visible waveform can flare wider than the actual opening, but the physical gap stays
        # legible and deterministic. Energy gives the song a gentle assist on louder beats.
        half = ring.gap * 0.5 * (1.0 + 0.16 * energy)
        return abs(self._gap_delta(ring, angle)) <= half

    def _spark(self, x: float, y: float, count: int = 5, white: bool = False) -> None:
        amount = max(0, int(round(count * self.cfg.glorp_particle_amount)))
        for _ in range(amount):
            a = self.fx.uniform(0, math.tau)
            speed = self.fx.uniform(90, 360)
            life = self.fx.uniform(0.22, 0.62)
            # 0 is used by GlorpRenderer as its white / blue particle family.
            self.particles.append(Particle(x, y, math.cos(a) * speed, math.sin(a) * speed,
                                           life, (0, 0 if white else 1),
                                           self.fx.uniform(1.3, 4.0), self.fx.uniform(0, 360),
                                           self.fx.uniform(-540, 540), life))

    def _shatter(self, ring: GlorpRing) -> None:
        count = max(12, int(round((42 + ring.radius * 0.18) * self.cfg.glorp_particle_amount)))
        for k in range(count):
            a = math.tau * k / count + self.fx.uniform(-0.025, 0.025)
            x = self.cx + ring.radius * math.cos(a)
            y = self.cy + ring.radius * math.sin(a)
            speed = self.fx.uniform(100, 480)
            life = self.fx.uniform(0.55, 1.35)
            self.particles.append(Particle(x, y, math.cos(a) * speed, math.sin(a) * speed,
                                           life, (0, 0), self.fx.uniform(1.0, 3.8),
                                           self.fx.uniform(0, 360), self.fx.uniform(-700, 700), life))

    def _clear_ring(self, ring: GlorpRing, emit: bool = True) -> None:
        if ring.escaped_vt is not None:
            return
        # Make the next burst visibly align with the ball's current opening. The negative sign
        # mirrors pygame's arc angle convention used by GlorpRenderer.
        p = self.ball.body.position
        ring.gap0 = -math.atan2(p.y - self.cy, p.x - self.cx) - ring.angle
        ring.escaped_vt = self.vt
        self.cleared += 1
        self.last_clear_vt = self.vt
        ring.shock_vt = self.vt
        self._spark(p.x, p.y, 3)
        if emit and (self.cleared == 1 or self.cleared % 3 == 0 or not self.alive_rings()):
            pitch = -2.0 + 15.0 * self.cleared / max(1, len(self.rings))
            self.events.append(SoundEvent(self.t, 0, "merge", vt=self.vt, pitch=pitch))
        if not self.alive_rings():
            self.finished_at = self.vt
            self.last_shatter = ring.index
            self._shatter(ring)
            self._spark(self.ball.body.position.x, self.ball.body.position.y, 72, white=True)
            self.events.append(SoundEvent(self.t, 0, "final", vt=self.vt, pitch=15.0))

    def _clear_next(self, count: int, align: bool = True) -> None:
        left = max(0, int(count))
        if not left:
            return
        for ring in self.rings:
            if left <= 0:
                break
            if ring.escaped_vt is not None:
                continue
            if align:
                p = self.ball.body.position
                ring.gap0 = -math.atan2(p.y - self.cy, p.x - self.cx) - ring.angle
            self._clear_ring(ring)
            left -= 1
            if self.finished_at is not None:
                break

    # ---------- physics ----------
    def _bounce(self, ring: GlorpRing, prev: Point) -> None:
        p = self.ball.body.position
        dx, dy = p.x - self.cx, p.y - self.cy
        d = max(1e-4, math.hypot(dx, dy))
        nx, ny = dx / d, dy / d
        vx, vy = self.ball.body.velocity.x, self.ball.body.velocity.y
        vn = vx * nx + vy * ny
        # Reflect the radial component and add a small sideways kick so the ball reads as alive.
        if abs(vn) > 1e-3:
            vx -= (1.0 + self.cfg.glorp_bounce) * vn * nx
            vy -= (1.0 + self.cfg.glorp_bounce) * vn * ny
        tangent = (-ny, nx)
        kick = (45.0 + 110.0 * self.audio_energy) * (1.0 if self.bounces % 2 else -1.0)
        vx += tangent[0] * kick
        vy += tangent[1] * kick
        self.ball.body.velocity = Point(vx, vy)
        # Put the centre just back on the safe side of the hairline.
        sign = 1.0 if math.hypot(prev.x - self.cx, prev.y - self.cy) >= ring.radius else -1.0
        target = ring.radius + sign * (self.ball.radius + self.cfg.glorp_ring_thickness * 0.7)
        self.ball.body.position = Point(self.cx + nx * target, self.cy + ny * target)
        self.bounces += 1
        self.heat = 1.0
        self.last_collision_vt = self.vt
        self.shockwaves.append({"x": self.ball.body.position.x, "y": self.ball.body.position.y,
                                "born": self.vt, "radius": 5.0})
        self._spark(self.ball.body.position.x, self.ball.body.position.y, 4)
        if self.cfg.drop_sounds and (not self.events or self.vt - self.events[-1].vt > 0.055):
            self.events.append(SoundEvent(self.t, 0, "drop", vt=self.vt, pitch=-5.0 + self.audio_energy * 4.0))

    def step(self, dt: float) -> None:
        if self.done:
            return
        dt = max(0.0, float(dt))
        previous = Point(self.ball.body.position.x, self.ball.body.position.y)
        energy = self._energy()
        for ring in self.rings:
            # Music drives the rotation, not just the colour: quiet sections breathe, loud sections
            # make the whole wedge travel faster without changing the authored composition.
            ring.angle += ring.spin * dt * (0.55 + 1.45 * energy)

        # Gravity plus the song's body: louder sections push the ball into the chorus cascade.
        v = self.ball.body.velocity
        v.y += self.cfg.glorp_gravity * (0.72 + 0.42 * energy) * dt
        self.ball.body.velocity = v
        self.ball.body.position = Point(v.x * dt + previous.x, v.y * dt + previous.y)
        p = self.ball.body.position
        prev_d = math.hypot(previous.x - self.cx, previous.y - self.cy)
        new_d = math.hypot(p.x - self.cx, p.y - self.cy)
        travel_in = new_d < prev_d
        angle = math.atan2(p.y - self.cy, p.x - self.cx)

        # One frame may cross several tightly packed rings. Process them outside -> inside in a
        # deterministic order; a gap clears, a wall reflects the ball and stops this frame's sweep.
        crossed = [r for r in self.rings if r.escaped_vt is None and
                   min(prev_d, new_d) - self.ball.radius * 0.12 <= r.radius <= max(prev_d, new_d) + self.ball.radius * 0.12]
        crossed.sort(key=lambda r: r.radius, reverse=travel_in)
        bounced = False
        for ring in crossed:
            if self._in_gap(ring, angle, energy):
                self._clear_ring(ring)
            elif not bounced:
                self._bounce(ring, previous)
                bounced = True
                break

        # Keep the full orb inside the dark countdown core. The old boundary kept it outside the
        # core, which is exactly the detached placement shown in the user's screenshot.
        p = self.ball.body.position
        d = math.hypot(p.x - self.cx, p.y - self.cy)
        core_safe = self._core_ball_radius()
        if d > core_safe:
            nx, ny = (p.x - self.cx) / max(1e-4, d), (p.y - self.cy) / max(1e-4, d)
            self.ball.body.position = Point(self.cx + nx * core_safe, self.cy + ny * core_safe)
            vn = self.ball.body.velocity.x * nx + self.ball.body.velocity.y * ny
            if vn > 0:
                self.ball.body.velocity = Point(self.ball.body.velocity.x - (1.0 + self.cfg.glorp_bounce) * vn * nx,
                                                self.ball.body.velocity.y - (1.0 + self.cfg.glorp_bounce) * vn * ny)

        # Leave a clear visual lane around the countdown digits. The comet remains inside the dark
        # core, but it never crosses the centre where it would make 810 -> 0 hard to read.
        p = self.ball.body.position
        d = math.hypot(p.x - self.cx, p.y - self.cy)
        counter_safe = self._counter_clear_radius()
        if d < counter_safe:
            if d < 1e-4:
                nx, ny = 1.0, 0.0
            else:
                nx, ny = (p.x - self.cx) / d, (p.y - self.cy) / d
            self.ball.body.position = Point(self.cx + nx * counter_safe, self.cy + ny * counter_safe)
            vn = self.ball.body.velocity.x * nx + self.ball.body.velocity.y * ny
            if vn < 0:
                self.ball.body.velocity = Point(self.ball.body.velocity.x - (1.0 + self.cfg.glorp_bounce) * vn * nx,
                                                self.ball.body.velocity.y - (1.0 + self.cfg.glorp_bounce) * vn * ny)

        # Keep a rectangular guard as a final fallback for unusual custom aspect ratios. The
        # contained-core clamp above is the primary boundary for the standard portrait.
        frame_margin = self._frame_margin()
        left, right = frame_margin, self.cfg.width - frame_margin
        top, bottom = frame_margin, self.cfg.height - frame_margin
        p = self.ball.body.position
        vx, vy = self.ball.body.velocity.x, self.ball.body.velocity.y
        if p.x < left:
            p.x = left
            if vx < 0:
                vx = -vx * self.cfg.glorp_bounce
        elif p.x > right:
            p.x = right
            if vx > 0:
                vx = -vx * self.cfg.glorp_bounce
        if p.y < top:
            p.y = top
            if vy < 0:
                vy = -vy * self.cfg.glorp_bounce
        elif p.y > bottom:
            p.y = bottom
            if vy > 0:
                vy = -vy * self.cfg.glorp_bounce
        self.ball.body.position = p
        self.ball.body.velocity = Point(vx, vy)

        # Authored assist: a quiet build clears single rings slowly; the chorus clears a visible
        # 15-30 ring cascade. The physical gap alignment keeps it looking like a successful pass.
        if self.cfg.glorp_auto_clear and self.finished_at is None:
            f = self.vt / max(0.001, self.duration)
            target = self._target_cleared(f)
            missing = target - self.cleared
            if missing > 0:
                if f < self.cfg.glorp_big_drop_at:
                    allowance = 1
                else:
                    allowance = max(2, int(round(3 + 16 * energy)))
                self._clear_next(min(missing, allowance), align=True)

        self.trail.append((self.ball.body.position.x, self.ball.body.position.y))
        if self.cfg.glorp_trail > 0:
            self.trail = self.trail[-int(self.cfg.glorp_trail):]
        else:
            self.trail.clear()
        self.heat *= math.exp(-dt * 5.5)
        for p in self.particles:
            p.x += p.vx * dt
            p.y += p.vy * dt
            p.vy += 380.0 * dt
            p.vx *= math.exp(-dt * 2.0)
            p.vy *= math.exp(-dt * 0.15)
            p.rot += p.spin * dt
            p.life -= dt
        self.particles = [p for p in self.particles if p.life > 0]
        self.shockwaves = [s for s in self.shockwaves if self.vt - s["born"] < 0.55]
        self.t += dt
        self.vt += dt

        if self.finished_at is None and self.vt >= self.duration:
            if self.cfg.glorp_auto_clear:
                self._clear_next(len(self.rings), align=True)
            else:
                self.timed_out = True

    @property
    def done(self) -> bool:
        if self.timed_out:
            return True
        if self.finished_at is not None:
            return self.vt >= self.finished_at + max(1.0, self.cfg.end_hold_seconds)
        return self.vt >= self.duration

    @property
    def won(self) -> bool:
        return self.finished_at is not None and self.cleared == len(self.rings)

    @property
    def best_tier(self) -> int:
        return 0

    @property
    def merges(self) -> int:
        return self.cleared

    @property
    def best_combo(self) -> int:
        return 0

    def shake_offset(self) -> tuple[float, float]:
        amp = min(9.0, self.heat * (1.5 + self.audio_bass * 2.5))
        return amp * math.sin(self.vt * 88.0), amp * math.cos(self.vt * 71.0)

    def stats(self) -> dict:
        return {"rings": len(self.rings), "cleared": self.cleared, "counter": self.counter,
                "counter_start": self.cfg.glorp_counter_start, "bounces": self.bounces,
                "music_reactive": self.music_loaded, "duration": round(self.duration, 2)}
