from pathlib import Path
import json
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "_docs"
EXCLUDED = {".git", ".github", "_site", "_docs", "scripts", "assets", "_layouts", "blogs", "courses", "about"}


def is_course_page(rel):
    parts = rel.parts
    if rel.as_posix() == "ai-system-design/README.md":
        return True
    return (
        len(parts) == 3
        and parts[0] == "ai-system-design"
        and re.match(r"^(0[1-9]|1[0-2])-", parts[1]) is not None
        and rel.suffix.lower() == ".md"
    )


def course_order(rel):
    if rel.as_posix() == "ai-system-design/README.md":
        return 0
    module = int(rel.parts[1][:2])
    name = rel.name
    if name.lower() == "readme.md":
        return module * 1000
    if name.startswith("lab-"):
        return module * 1000 + 900
    lesson = re.match(r"^\d{2}\.(\d+)", name)
    return module * 1000 + (int(lesson.group(1)) if lesson else 800)


def course_permalink(rel):
    if rel.as_posix() == "ai-system-design/README.md":
        return "/ai-system-design/index.html"
    if rel.name.lower() == "readme.md":
        return f"/{rel.parent.as_posix()}/index.html"
    return f"/{rel.with_suffix('.html').as_posix()}"


def rewrite_course_links(content):
    def replace_link(match):
        target = match.group(1)
        if target.startswith(("http://", "https://", "mailto:", "#")):
            return match.group(0)
        if target == "README.md":
            target = "index.html"
        elif target.endswith("/README.md"):
            target = target[:-len("README.md")] + "index.html"
        elif target.endswith(".md"):
            target = target[:-3] + ".html"
        return "](" + target + ")"
    return re.sub(r"\]\(([^)]+)\)", replace_link, content)


if DEST.exists():
    shutil.rmtree(DEST)
DEST.mkdir(parents=True)

count = 0
course_count = 0
for source in ROOT.rglob("*.md"):
    rel = source.relative_to(ROOT)
    if any(part in EXCLUDED for part in rel.parts):
        continue

    course_page = is_course_page(rel)
    if source.name.lower() in {"readme.md", "aboutme.md"} and not course_page:
        continue

    content = source.read_text(encoding="utf-8")
    title = next(
        (line[2:].strip() for line in content.splitlines() if line.startswith("# ")),
        source.stem.replace("-", " ").title(),
    )
    section = (
        rel.parts[1].replace("-", " ").title()
        if course_page and len(rel.parts) > 1
        else (
            rel.parts[0].replace("-", " ").replace("_", " ").title()
            if len(rel.parts) > 1
            else "General Knowledge"
        )
    )
    description = re.sub(r"^#+.*$", "", content, flags=re.M).strip()
    description = re.sub(r"\s+", " ", description)
    description = re.sub(r"[\[\]`*_]", "", description)[:180]

    target = DEST / rel
    target.parent.mkdir(parents=True, exist_ok=True)

    if course_page:
        content = rewrite_course_links(content)
        permalink = course_permalink(rel)
        front_matter = (
            "---\n"
            "layout: course\n"
            f"title: {json.dumps(title, ensure_ascii=False)}\n"
            f"section: {json.dumps(section, ensure_ascii=False)}\n"
            f"description: {json.dumps(description, ensure_ascii=False)}\n"
            f"permalink: {permalink}\n"
            f"course_order: {course_order(rel)}\n"
            "---\n\n"
        )
        course_count += 1
    else:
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

print(f"Prepared {count} knowledge documents, including {course_count} AI system design course pages.")

# Remove source Markdown only from this temporary Actions checkout.
# The original files in the GitHub repository remain unchanged.
for source in ROOT.rglob("*.md"):
    rel = source.relative_to(ROOT)
    if any(part in EXCLUDED for part in rel.parts):
        continue
    if source.name.lower() in {"readme.md", "aboutme.md"} and not is_course_page(rel):
        continue
    source.unlink()

print("Removed source Markdown from the temporary build workspace.")
