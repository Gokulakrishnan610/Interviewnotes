"""Packs all the notes into the website/ folder.

Run this after changing any .md file:   python3 build_website.py
Then upload the website/ folder again.
"""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE = ROOT / "website"

# (section name, folder) in reading order. Add a line here for a new folder.
SECTIONS = [
    ("Java", "Start here", "05_java", False),
    ("Java", "Core Java", "05_java/1_core_java", True),
    ("Java", "DSA patterns", "05_java/2_dsa_patterns", True),
    ("Java", "OOP", "05_java/3_oops", True),
    ("Java", "Java interview questions", "05_java/4_java_interview", True),
    ("Java", "Methods reference", "05_java/5_java_methods_reference", True),
    ("Python", "Start here", "11_python", False),
    ("Python", "Core Python", "11_python/1_core_python", True),
    ("Python", "DSA patterns", "11_python/2_dsa_patterns", True),
    ("Python", "OOP", "11_python/6_oops", True),
    ("Python", "Python interview questions", "11_python/3_python_interview", True),
    ("JavaScript and React", "JavaScript questions", "09_javascript", True),
    ("JavaScript and React", "React questions", "10_react", True),
    ("Low-level design", "Design patterns", "06_lld_design_patterns", True),
    ("Low-level design", "Design patterns in Python", "11_python/4_lld_design_patterns", True),
    ("Database", "SQL basics", "03_sql_basics", True),
    ("Database", "Database concepts", "04_database_questions", True),
    ("CS fundamentals", "OS, networks, web, SE", "07_cs_fundamentals", True),
    ("HR interview", "Self-intro and HR questions", "08_hr_interview", True),
    ("Projects", "MVC student app", "01_mvc_crud_student", True),
    ("Projects", "Parking lot design", "02_lld_parking_lot", True),
    ("Projects", "Python MVC student app", "11_python/5_projects/1_mvc_student_app", True),
    ("Projects", "Python parking lot design", "11_python/5_projects/2_lld_parking_lot", True),
]
LANGUAGES = {".java": "java", ".sql": "sql", ".py": "python"}


def make_page(path):
    text = path.read_text(encoding="utf-8")
    if path.suffix != ".md":                       # show a code file as a page
        lang = LANGUAGES[path.suffix]
        return path.name, f"# {path.name}\n\n```{lang}\n{text.rstrip()}\n```\n"
    heading = re.search(r"^# (.+)$", text, re.M)
    title = heading.group(1) if heading else path.stem
    title = "Overview" if path.name == "README.md" else re.sub(r"^\d+[a-z]?\s*[–-]\s*", "", title)
    return title.replace("`", ""), text


pages = []
for group, section, folder, deep in SECTIONS:
    base = ROOT / folder
    found = base.rglob("*") if deep else base.glob("*")
    files = [p for p in found if p.suffix in (".md", *LANGUAGES) and "out" not in p.parts]
    files.sort(key=lambda p: (p.suffix != ".md", p.name != "README.md", str(p)))
    for p in files:
        title, text = make_page(p)
        pages.append({"id": p.relative_to(ROOT).as_posix(), "group": group,
                      "section": section, "title": title, "text": text})

content = "window.NOTES = " + json.dumps(pages, ensure_ascii=False) + ";\n"
(SITE / "content.js").write_text(content, encoding="utf-8")

# A new version number makes phones download the new notes.
page_html = (SITE / "index.html").read_text(encoding="utf-8")
worker = (ROOT / "website_sw_template.js").read_text(encoding="utf-8")
version = hashlib.sha256((content + page_html + worker).encode()).hexdigest()[:10]
(SITE / "sw.js").write_text(worker.replace("__VERSION__", version), encoding="utf-8")
print(f"Packed {len(pages)} pages, {len(content) // 1024} KB, version {version}")
