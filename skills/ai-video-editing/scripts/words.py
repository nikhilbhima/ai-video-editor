# English words with timings from Peel Listen 1 (46 MB, Apache 2.0), on the CPU of any OS, no internet after the
# first run. Other languages: Whisper (Setup by OS).
# uv run --with sherpa-onnx --with soundfile --with huggingface_hub python words.py ref.wav > ref.json
# ref.wav is 16 kHz mono: ffmpeg -i in.mp4 -ar 16000 -ac 1 ref.wav. Prints [{"start", "end", "word"}] in seconds.
import json, pathlib, re, sys, numpy as np, sherpa_onnx, soundfile as sf
from huggingface_hub import snapshot_download
RATE, SIZE = 16000, "46mb"                    # "71mb" makes slightly fewer mistakes
home = pathlib.Path(snapshot_download("BananaPeelLabs/peel-listen-1", local_dir="models/peel-listen-1",
                                      allow_patterns=[f"{SIZE}/*", "bpe.vocab", "low-memory.cfg"]))
part = lambda name: str(home / SIZE / name)
model = sherpa_onnx.OfflineRecognizer.from_transducer(
    encoder=part("encoder.int8.onnx"), decoder=part("decoder.int8.onnx"), joiner=part("joiner.int8.onnx"),
    tokens=part("tokens.txt"), num_threads=3, decoding_method="modified_beam_search", max_active_paths=4,
    modeling_unit="bpe", bpe_vocab=str(home / "bpe.vocab"), provider="cpu:" + str(home / "low-memory.cfg"))
sound, rate = sf.read(sys.argv[1], dtype="float32", always_2d=True)
if rate != RATE:
    sys.exit("Make a 16 kHz mono file first: ffmpeg -i in.mp4 -ar 16000 -ac 1 ref.wav")
sound = sound.mean(axis=1)

def pieces(audio, shortest=15, longest=25):   # the model skips words past 30 s, so cut at the quietest moment
    start, step = 0, RATE // 5
    while len(audio) - start > longest * RATE:
        window = audio[start + shortest * RATE:start + longest * RATE]
        loud = [np.square(window[i:i + step]).mean() for i in range(0, len(window) - step, step // 2)]
        cut = start + shortest * RATE + int(np.argmin(loud)) * (step // 2) + step // 2
        yield start, audio[start:cut]
        start = cut
    yield start, audio[start:]

words = []
for start, audio in pieces(sound):
    stream = model.create_stream()
    stream.accept_waveform(RATE, np.pad(audio, (0, max(0, RATE - len(audio)))))  # at least one second
    model.decode_stream(stream)
    spoken, edge = [], (start + len(audio)) / RATE
    for token, at in zip(stream.result.tokens, stream.result.timestamps):
        if token.startswith(" ") or not spoken:  # a leading space starts a new word
            spoken.append({"text": "", "times": []})
        if token.strip():
            spoken[-1]["text"] += token.strip()
            spoken[-1]["times"].append(start / RATE + at)
    for w in spoken:                          # the model writes marks: "<cap>" capitalises, "<,>" is a comma
        for bit in filter(None, re.split(r"(<[^<>]+>)", w["text"])):
            if bit.startswith("<"):
                if words and bit == "<cap>":
                    words[-1]["word"] = words[-1]["word"][:1].upper() + words[-1]["word"][1:]
                elif words and bit == "<upp>":
                    words[-1]["word"] = words[-1]["word"].upper()
                elif words and bit in ("<.>", "<,>", "<?>"):
                    words[-1]["word"] += bit[1]
            elif w["times"]:
                t = w["times"]               # a word's first piece can be stamped long before it is said
                begin = t[1] if len(t) > 1 and t[1] - t[0] > 0.6 else t[0]
                words.append({"start": begin, "last": t[-1], "edge": edge, "word": bit})

for i, w in enumerate(words):
    after = words[i + 1]["start"] if i + 1 < len(words) else w["edge"]
    w["end"] = round(max(w["start"] + 0.05, min(after, w["last"] + 0.25, w["edge"])), 2)
    w["start"] = round(w["start"], 2)
print(json.dumps([{"start": w["start"], "end": w["end"], "word": w["word"]} for w in words]))
