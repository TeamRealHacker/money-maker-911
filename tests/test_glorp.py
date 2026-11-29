"""🔵 Glorp Countdown: dense, audio-reactive rings and an uploadable music track."""
import math
import os
import wave
from pathlib import Path

import numpy as np

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import pygame  # noqa: E402

from mm911.config import MergeConfig  # noqa: E402
from mm911.modes.glorp import GlorpSim  # noqa: E402
from mm911.modes.registry import MODES, renderer_for, sim_for  # noqa: E402


def test_glorp_is_registered_and_starts_at_960():
    cfg = MergeConfig(mode="glorp", max_seconds=4, glorp_duration=4, glorp_rings=48)
    sim = sim_for(cfg)
    assert MODES["glorp"] == "🔵 Glorp Countdown"
    assert isinstance(sim, GlorpSim)
    assert sim.counter == 960 and sim.rings_left == 48
    assert type(renderer_for(cfg, 0.25)).__name__ == "GlorpRenderer"


def test_glorp_reaches_zero_and_shatters_the_last_ring():
    sim = GlorpSim(MergeConfig(mode="glorp", max_seconds=6, glorp_duration=6, glorp_rings=64, seed=7))
    while not sim.done:
        sim.step(1 / 30)
    assert sim.won and sim.counter == 0
    assert sim.cleared == len(sim.rings) == 64
    assert sim.last_shatter == sim.rings[-1].index
    assert any(event.kind == "final" for event in sim.events)


def test_glorp_reference_defaults_have_spacing_and_a_swept_opening():
    cfg = MergeConfig(mode="glorp")
    assert cfg.glorp_rings < 128
    assert cfg.glorp_core_radius > cfg.glorp_inner_radius * 0.8
    assert cfg.glorp_outer_radius > 900
    sim = GlorpSim(cfg, seed=3)
    assert sim.rings[0].gap0 > sim.rings[-1].gap0
    assert cfg.glorp_watermark == "glorpsim"
    assert cfg.glorp_final_text == "which song next?"


def test_glorp_ball_starts_inside_the_visible_countdown_core():
    cfg = MergeConfig(mode="glorp", width=1080, height=1920)
    sim = GlorpSim(cfg, seed=4)
    p = sim.ball.body.position
    assert 0 < p.x < cfg.width and 0 < p.y < cfg.height
    d = math.hypot(p.x - sim.cx, p.y - sim.cy)
    assert sim._counter_clear_radius() <= d <= sim._core_ball_radius()
    assert d + sim.ball.radius <= cfg.glorp_core_radius + 1e-6


def test_glorp_physics_gap_matches_the_drawn_gap():
    cfg = MergeConfig(mode="glorp")
    sim = GlorpSim(cfg, seed=4)
    ring = sim.rings[0]
    visible = -(ring.gap0 + ring.angle)
    assert sim._in_gap(ring, visible, 0.0)
    assert not sim._in_gap(ring, visible + np.pi, 0.0)


def test_glorp_keeps_the_whole_ball_inside_the_field():
    cfg = MergeConfig(mode="glorp", glorp_duration=4, max_seconds=4)
    sim = GlorpSim(cfg, seed=7)
    while not sim.done:
        sim.step(1 / 30)
        p = sim.ball.body.position
        d = math.hypot(p.x - sim.cx, p.y - sim.cy)
        margin = sim._frame_margin()
        assert d + sim.ball.radius <= cfg.glorp_core_radius + 1e-6
        assert sim._counter_clear_radius() - 1e-6 <= d <= sim._core_ball_radius() + 1e-6
        assert d + sim.ball.radius <= cfg.glorp_outer_radius + 1e-6
        assert margin - 1e-6 <= p.x <= cfg.width - margin + 1e-6
        assert margin - 1e-6 <= p.y <= cfg.height - margin + 1e-6


def test_glorp_music_changes_the_rendered_picture():
    cfg = MergeConfig(mode="glorp", glorp_rings=32)
    quiet = GlorpSim(cfg, seed=8)
    loud = GlorpSim(cfg, seed=8)
    quiet._energy = lambda t=None: 0.04
    loud._energy = lambda t=None: 1.0
    quiet_render = renderer_for(cfg, 0.25)
    loud_render = renderer_for(cfg, 0.25)
    quiet_frame = pygame.surfarray.array3d(quiet_render.draw(quiet)).copy()
    loud_frame = pygame.surfarray.array3d(loud_render.draw(loud)).copy()
    quiet_render.close()
    loud_render.close()
    assert np.abs(loud_frame.astype(np.int16) - quiet_frame.astype(np.int16)).sum() > 1000


def test_glorp_ball_is_visible_inside_the_core():
    cfg = MergeConfig(mode="glorp", glorp_rings=32)
    sim = GlorpSim(cfg, seed=8)
    render = renderer_for(cfg, 0.25)
    frame = pygame.surfarray.array3d(render.draw(sim))
    render.close()
    x = int(sim.ball.body.position.x * 0.25)
    y = int(sim.ball.body.position.y * 0.25)
    patch = frame[max(0, x - 3):x + 4, max(0, y - 3):y + 4]
    assert patch.size and int(patch[:, :, 0].max()) > int(patch[:, :, 1].max())


def test_old_glorp_saved_look_migrates_without_losing_music():
    cfg = MergeConfig.from_dict({"mode": "glorp", "glorp_rings": 160, "music_path": "my-song.mp3",
                                 "glorp_watermark": "custom", "glorp_gap_deg": 24})
    assert cfg.glorp_rings == 96 and cfg.glorp_inner_radius == 225
    assert cfg.music_path == "my-song.mp3" and cfg.glorp_watermark == "custom"


def test_glorp_uses_any_decodable_song_for_duration_and_energy(tmp_path: Path):
    sr = 44100
    t = np.arange(sr * 2, dtype=np.float32) / sr
    audio = (0.3 * np.sin(2 * np.pi * 220 * t)).astype(np.float32)
    song = tmp_path / "my-song.wav"
    with wave.open(str(song), "wb") as out:
        out.setnchannels(1)
        out.setsampwidth(2)
        out.setframerate(sr)
        out.writeframes((audio * 32767).astype(np.int16).tobytes())
    sim = GlorpSim(MergeConfig(mode="glorp", music_path=str(song), max_seconds=10, glorp_rings=32))
    assert sim.music_loaded and abs(sim.duration - 2.0) < 0.05
    assert len(sim.audio_envelope) > 0 and 0.0 <= sim.audio_energy <= 1.0
