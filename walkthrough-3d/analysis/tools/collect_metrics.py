"""Collect build metrics from a walkthrough-3d checkout.
usage: python3 tools/collect_metrics.py /path/to/walkthrough-3d > data/metrics.json
Counts what the repo itself records: commits, critic rounds and verdicts, critic images
and their estimated image-token cost, source sizes, payload size. No network access."""
import json, pathlib, re, subprocess, sys

root = pathlib.Path(sys.argv[1]).resolve()
def git(*a): return subprocess.run(["git", "-C", str(root), *a], capture_output=True, text=True).stdout.strip()
def lines(glob): return sum(len(p.read_text(errors="ignore").splitlines()) for p in root.glob(glob))
def size(glob): return sum(p.stat().st_size for p in root.glob(glob) if p.is_file())

log = git("log", "--format=%ad|%s", "--date=short").splitlines()
critic = (root / "docs/critic-log.md").read_text()
rounds = sorted({int(n) for m in re.findall(r"[Rr]ounds? (\d+)(?: and (\d+))?", critic) for n in m if n})
imgs = [p for p in (root / "renders/critic").rglob("*") if p.suffix in (".jpg", ".png")]
est = 0
try:
    from PIL import Image
    for p in imgs:
        w, h = Image.open(p).size
        s = min(1.0, 1568 / max(w, h))           # long edge is downscaled to about 1568 px
        est += int(w * s * h * s / 750)          # about (w x h) / 750 tokens per image
except ImportError:
    est = None

out = {
    "commits": len(log),
    "first_commit": log[-1].split("|")[0] if log else None,
    "last_commit": log[0].split("|")[0] if log else None,
    "active_days": len({l.split("|")[0] for l in log}),
    "critic_rounds": len(rounds),
    "critic_verdict_rows": {"yes": critic.count("| yes"), "no": critic.count("| no")},
    "critic_images": len(imgs),
    "critic_image_tokens_estimate": est,
    "critic_renders_mb": round(size("renders/critic/**/*") / 1e6, 1),
    "plan_json_counts": {k: len(v) for k, v in json.loads((root / "data/plan.json").read_text()).items() if isinstance(v, list)},
    "source_lines": {
        "blender_py": lines("blender/*.py"),
        "tools": lines("tools/*.py") + lines("tools/*.mjs"),
        "viewer_js": lines("viewer/src/*.js"),
        "docs_md": lines("docs/*.md"),
        "hand_authored_pixels": lines("tools/plan_src.py") + lines("tools/design_src.py"),
    },
    "viewer_payload_mb": round(size("viewer/public/house/**/*") / 1e6, 1),
}
print(json.dumps(out, indent=2))
