from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "_docs"
EXCLUDED = {".git", ".github", "_site", "_docs", "scripts", "assets", "_layouts"}

if DEST.exists():
    shutil.rmtree(DEST)
DEST.mkdir(parents=True)
count = 0
for source in ROOT.rglob("*.md"):
    rel = source.relative_to(ROOT)
    if any(part in EXCLUDED for part in rel.parts) or source.name.lower() in {"readme.md", "aboutme.md"}:
        continue
    text = source.read_text(encoding="utf-8")
    title = next((line[2:].strip() for line in text.splitlines() if line.startswith("# ")), source.stem.replace("-", " ").title())
    section = rel.parts[0].replace("-", " ").replace("_", " ").title() if len(rel.parts) > 1 else "General Knowledge"
    description = re.sub(r"^#+.*$", "", text, flags=re.M).strip().split("\n\n", 1)[0]
    description = re.sub(r"[\[\]`*_]", "", description)[:180].replace('"', "'")
    quote = lambda value: '"' + value.replace('\\', '\\\\').replace('"', '\\"') + '"'
    target = DEST / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    front = "---\ntitle: " + quote(title) + "\nsection: " + quote(section) + "\ndescription: " + quote(description) + "\npermalink: /knowledge/" + rel.with_suffix("").as_posix() + "/\n---\n\n"
    target.write_text(front + text, encoding="utf-8")
    count += 1
print(f"Prepared {count} knowledge documents.")
