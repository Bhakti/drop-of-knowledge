from pathlib import Path
import json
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

    content = source.read_text(encoding="utf-8")
    title = next(
        (line[2:].strip() for line in content.splitlines() if line.startswith("# ")),
        source.stem.replace("-", " ").title(),
    )
    section = (
        rel.parts[0].replace("-", " ").replace("_", " ").title()
        if len(rel.parts) > 1
        else "General Knowledge"
    )
    description = re.sub(r"^#+.*$", "", content, flags=re.M).strip()
    description = re.sub(r"\s+", " ", description)
    description = re.sub(r"[\[\]`*_]", "", description)[:180]

    target = DEST / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    front_matter = (
        "---\n"
        f"title: {json.dumps(title, ensure_ascii=False)}\n"
        f"section: {json.dumps(section, ensure_ascii=False)}\n"
        f"description: {json.dumps(description, ensure_ascii=False)}\n"
        f"permalink: /knowledge/{rel.with_suffix('').as_posix()}/\n"
        "---\n\n"
    )
    target.write_text(front_matter + content, encoding="utf-8")
    count += 1

print(f"Prepared {count} knowledge documents.")
