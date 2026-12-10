#!/usr/bin/env python3
# Generate the art in bbmanifest.py with Codex image generation, a few per session.
# Usage: ART_RAW=<folder outside the repo> python3 -I run.py   (raw PNGs go to $ART_RAW/<id>.png; ONLY=<id prefix>)
import os, subprocess, sys, shutil, time, pathlib
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE)); from bbmanifest import STYLE, KIND, ITEMS
GEN = pathlib.Path.home() / ".codex/generated_images"
RAW = pathlib.Path(os.environ["ART_RAW"]); RAW.mkdir(parents=True, exist_ok=True)
BATCH = int(os.environ.get("BATCH", 5))

def prompt(batch):
    lines = [f"Use your image generation tool to make exactly {len(batch)} images, one tool call per image, in the "
             "order listed. Do not write any files or code. After all of them, reply with one line per image: its "
             "number and \"done\".", "", "Shared style for every image: " + STYLE, ""]
    for n, (_id, kind, subj) in enumerate(batch, 1):
        lines.append(f"{n}. {KIND[kind]} Subject: {subj}")
    return "\n".join(lines)

def run(batch):
    before = set(os.listdir(GEN))
    r = subprocess.run(["timeout", "600", "codex", "exec", "-m", "gpt-6-luna", "-c", "model_reasoning_effort=low",
                        "-s", "read-only", "--skip-git-repo-check", prompt(batch)],
                       stdin=subprocess.DEVNULL, capture_output=True, text=True)
    new = [GEN / d for d in set(os.listdir(GEN)) - before]
    imgs = sorted((p for d in new for p in d.glob("*.png")), key=lambda p: p.stat().st_mtime)
    if len(imgs) != len(batch):
        print(f"  MISMATCH exit={r.returncode} got {len(imgs)} for {[b[0] for b in batch]}", flush=True)
        print("  " + (r.stdout + r.stderr)[-400:].replace("\n", " "), flush=True)
        return False
    for (_id, _, _), p in zip(batch, imgs):
        out = RAW / (_id.replace("/", "__") + ".png"); shutil.copy(p, out)
    return True

todo = [i for i in ITEMS if not (RAW / (i[0].replace("/", "__") + ".png")).exists()]
only = os.environ.get("ONLY")
if only: todo = [i for i in todo if i[0].startswith(only)]
print(f"{len(todo)} to make", flush=True)
for k in range(0, len(todo), BATCH):
    b = todo[k:k + BATCH]; t = time.time()
    ok = run(b)
    if not ok:  # retry one at a time
        for i in b:
            if not (RAW / (i[0].replace("/", "__") + ".png")).exists(): run([i])
    print(f"batch {k // BATCH + 1}: {'ok' if ok else 'retried'} {int(time.time() - t)}s", flush=True)
missing = [i[0] for i in ITEMS if not (RAW / (i[0].replace("/", "__") + ".png")).exists()]
print("MISSING:", missing, flush=True)
