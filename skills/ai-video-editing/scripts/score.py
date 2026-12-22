# Plays written notes with real, free (CC0) orchestra recordings: Versilian Studios VSCO 2 Community Edition.
# uv run --with librosa --with soundfile python score.py score.json   ->  score.wav and one stem per instrument
import json, pathlib, re, sys, urllib.parse, urllib.request, librosa, numpy as np, soundfile as sf
from concurrent.futures import ThreadPoolExecutor
SR, BPM = 48000, 120; BEAT = 60 / BPM
REPO, LIB = "sgossner/VSCO-2-CE", pathlib.Path("vsco"); LIB.mkdir(exist_ok=True)
DIRS = {"bass": "Strings/Solo Contrabass/SusVib", "cello": "Strings/Cello Section/susvib",
        "viola": "Strings/Viola Section/susvib", "violin": "Strings/Violin Section/susVib",
        "horn": "Brass/F Horn/sus", "harp": "Strings/Harp"}
def fetch(name, *urls):                       # the CDN copy is far faster than GitHub, which is the backup
    p = LIB / name
    for u in urls if not p.exists() else ():
        try: p.write_bytes(urllib.request.urlopen(u, timeout=60).read()); break
        except OSError as e: print(f"{name}: {e}")
    return p
tree = json.loads(fetch("tree.json", f"https://api.github.com/repos/{REPO}/git/trees/master?recursive=1").read_text())["tree"]
cache = {}
def nearest(inst, want):                      # the recording closest to the note, as (its real pitch by name, path)
    up = 0 if inst == "harp" else 12          # this library names most notes an octave low, the harp correctly
    files = [(librosa.note_to_midi(m[1]) + up, t["path"]) for t in tree if t["path"].rpartition("/")[0] == DIRS[inst]
             and (m := re.search(r"_([A-G]#?\d)(?:_|\.)", t["path"]))]
    return min(files, key=lambda f: (abs(f[0] - want), f[1]))
def download(path):
    q = urllib.parse.quote(path)
    return fetch(path.replace("/", "_"), f"https://cdn.jsdelivr.net/gh/{REPO}@master/{q}",
                 f"https://raw.githubusercontent.com/{REPO}/master/{q}")
def sample(inst, want):
    named, path = nearest(inst, want)
    if path not in cache:
        y, sr = sf.read(download(path))
        y = librosa.resample(y.T, orig_sr=sr, target_sr=SR); a = abs(y).max(0)
        y = y[:, np.argmax(a > .2 * a.max()):] / a.max()                  # cut the slow start, so notes land on the beat
        hz = np.median(librosa.yin(y[:, SR // 4:SR].mean(0), fmin=30, fmax=2500, sr=SR, frame_length=8192))
        cache[path] = y, librosa.hz_to_midi(hz)
        if abs(cache[path][1] - named) > .6: print(f"check {path}: named {named}, plays {cache[path][1]:.1f}")
    return cache[path]
def play(notes, seconds):                     # notes: (instrument, "A2", start beat, length in beats, loudness 0 to 1)
    stems = {}
    with ThreadPoolExecutor(8) as pool: list(pool.map(download, {nearest(n[0], librosa.note_to_midi(n[1]))[1] for n in notes}))
    for inst, name, beat, beats, gain in notes:
        want = librosa.note_to_midi(name); y, plays = sample(inst, want)
        y = librosa.resample(y, orig_sr=SR, target_sr=SR / 2 ** ((want - plays) / 12))
        out = stems.setdefault(inst, np.zeros((2, int(seconds * SR)))); left, at = beats * BEAT, beat * BEAT
        while left > 0:                       # a long note is bowed again before the recording runs out
            d = min(left, max(1, y.shape[1] / SR - 1.2)); n = min(y.shape[1], int((d + .6) * SR)); s = y[:, :n].copy()
            s[:, :240] *= np.linspace(0, 1, 240); k = min(n, int(.6 * SR)); s[:, -k:] *= np.cos(np.linspace(0, np.pi / 2, k)) ** 2
            i = int(at * SR); s = s[:, :out.shape[1] - i]; out[:, i:i + s.shape[1]] += s * gain; at += d; left -= d
    return stems
if __name__ == "__main__":
    s = json.load(open(sys.argv[1])); stems = play(s["notes"], s["seconds"]); mix = sum(stems.values())
    n = mix.shape[1]; hall = np.random.default_rng(1).standard_normal((2, 2 * SR)) * np.exp(-np.arange(2 * SR) / (.45 * SR))
    wet = np.fft.irfft(np.fft.rfft(mix, 2 * n) * np.fft.rfft(hall / np.sqrt((hall[0] ** 2).sum()), 2 * n))[:, :n]
    for k, v in stems.items(): sf.write(f"stem-{k}.wav", v.T, SR)
    mix = mix + .25 * wet          # one shared hall, so the players sound like they are in the same room
    sf.write("score.wav", (mix / abs(mix).max() * .8).T, SR)
