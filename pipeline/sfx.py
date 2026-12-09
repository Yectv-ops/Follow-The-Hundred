"""Sound design (CLAUDE.md section 4): synthesised effects, no downloads, no licences to track.

    python pipeline/sfx.py make            # (re)create assets/sfx/*.wav
    python pipeline/sfx.py plan <slug>     # write work/<slug>/sfx.json from the episode timeline

mix.py puts every effect 20 dB under the voice.
"""
import json
import sys
import wave

import numpy as np

from common import ROOT, WORK
from timeline import FPS, starts, transition_for

SR = 48000
OUT = ROOT / "assets" / "sfx"


def save(name: str, x: np.ndarray) -> None:
    x = x / (np.max(np.abs(x)) + 1e-9) * 0.9
    st = np.stack([x, x], axis=1)
    with wave.open(str(OUT / f"{name}.wav"), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())


def env(n, a, r):
    e = np.ones(n)
    ai, ri = int(a * SR), int(r * SR)
    e[:ai] = np.linspace(0, 1, ai)
    e[-ri:] *= np.linspace(1, 0, ri) ** 2
    return e


def make() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(7)
    # whoosh: noise through a sweeping band-pass (done in the frequency domain per block)
    n = int(0.55 * SR)
    noise = rng.standard_normal(n)
    out = np.zeros(n)
    blk = 1024
    for k in range(0, n, blk // 2):
        seg = noise[k : k + blk]
        if len(seg) < blk:
            break
        win = np.hanning(blk)
        spec = np.fft.rfft(seg * win)
        fr = np.fft.rfftfreq(blk, 1 / SR)
        c = 400 + 3600 * np.sin(np.pi * k / n)  # centre frequency rises and falls
        spec *= np.exp(-(((fr - c) / (c * 0.6)) ** 2))
        out[k : k + blk] += np.fft.irfft(spec)
    save("whoosh", out * env(n, 0.18, 0.3))
    # tick: short bright click for a number landing
    n = int(0.06 * SR)
    t = np.arange(n) / SR
    save("tick", (np.sin(2 * np.pi * 2400 * t) + 0.5 * np.sin(2 * np.pi * 3600 * t)) * np.exp(-t * 90))
    # pop: soft pitch-drop for a 3D object appearing
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    f = 700 * np.exp(-t * 9) + 180
    save("pop", np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 14))
    # chime: two warm partials for the summary bar
    n = int(1.2 * SR)
    t = np.arange(n) / SR
    save("chime", (np.sin(2 * np.pi * 523.25 * t) + 0.6 * np.sin(2 * np.pi * 784 * t) + 0.3 * np.sin(2 * np.pi * 1046.5 * t)) * np.exp(-t * 3.5) * env(n, 0.005, 0.3))
    print("wrote", sorted(p.name for p in OUT.glob("*.wav")))


def plan(slug: str) -> None:
    p = WORK / slug / "episode.built.json"
    if not p.exists():
        p = WORK / slug / "episode.json"
    ep = json.loads(p.read_text())
    sc = ep["scenes"]
    st = starts(sc)
    n_slices = len(ep["split"]["slices"])
    fx = []
    for i, (s, t0) in enumerate(zip(sc, st)):
        if transition_for(s, i) != "none":
            fx.append({"file": "assets/sfx/whoosh.wav", "at": round(t0, 3)})
        t = s["type"]
        if t.startswith("three-"):
            fx.append({"file": "assets/sfx/pop.wav", "at": round(t0 + 0.25, 3)})
        if t == "number":
            fx.append({"file": "assets/sfx/tick.wav", "at": round(t0 + 0.3, 3)})
        if t == "bar":
            for k in range(int(s.get("upTo") or n_slices)):
                fx.append({"file": "assets/sfx/tick.wav", "at": round(t0 + (k * 12 + 6) / FPS, 3)})
        if t == "summary":
            for k in range(n_slices):
                fx.append({"file": "assets/sfx/tick.wav", "at": round(t0 + (k * 8 + 6) / FPS, 3)})
            fx.append({"file": "assets/sfx/chime.wav", "at": round(t0 + (n_slices * 8 + 10) / FPS, 3)})
    out = WORK / slug / "sfx.json"
    out.write_text(json.dumps(fx, indent=1) + "\n")
    print(f"{len(fx)} effects -> {out.relative_to(ROOT)}")


if __name__ == "__main__":
    make() if sys.argv[1] == "make" else plan(sys.argv[2])
