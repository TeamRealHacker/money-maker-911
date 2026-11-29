"""🔵 Glorp Countdown: dense, audio-reactive rings and an uploadable music track."""
import os
import wave
from pathlib import Path

import numpy as np

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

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
