"""Write a practice-questions page after every DSA topic page (Java and Python).

Every LeetCode slug is checked against LeetCode once; the title and difficulty are
saved in verified.json, so later runs work offline. A slug that doesn't exist or is
paid-only stops the script.

    python3 tools/practice_questions/gen.py
"""
import json
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from problems import NEETCODE_150, TOPICS  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
CACHE = HERE / "verified.json"
FOLDERS = [ROOT / "05_java/2_dsa_patterns", ROOT / "11_python/2_dsa_patterns"]
MARK = "<!-- practice-link -->"

LEVELS = {
    1: ("Level 1 – Service companies", "Infosys, Accenture, TCS, Wipro, Cognizant. Easy problems that test the basic idea."),
    2: ("Level 2 – Zoho level", "Zoho, Freshworks and similar. Easy to medium, more array, string and matrix work."),
    3: ("Level 3 – Product companies", "Google, Amazon, Microsoft and similar. Medium and hard, the NeetCode 150 style."),
}


def lookup(slug):
    body = json.dumps({
        "query": "query q($s:String!){question(titleSlug:$s){title difficulty isPaidOnly}}",
        "variables": {"s": slug},
    }).encode()
    req = urllib.request.Request("https://leetcode.com/graphql", data=body, headers={
        "Content-Type": "application/json", "Referer": "https://leetcode.com", "User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)["data"]["question"]


def main():
    cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    bad = []
    for _, (_, items) in TOPICS.items():
        for _, slug, _ in items:
            if slug not in cache:
                q = lookup(slug)
                time.sleep(0.3)
                if q is None or q["isPaidOnly"]:
                    bad.append(slug)
                    continue
                cache[slug] = {"title": q["title"], "difficulty": q["difficulty"]}
    CACHE.write_text(json.dumps(cache, indent=1, sort_keys=True) + "\n")
    if bad:
        sys.exit("not found or paid-only: " + ", ".join(bad))

    total = 0
    for stem, (name, items) in TOPICS.items():
        num = stem[:2]
        diff = {}
        for _, slug, _ in items:
            d = cache[slug]["difficulty"]
            diff[d] = diff.get(d, 0) + 1
        counts = ", ".join(f"{diff[d]} {d}" for d in ("Easy", "Medium", "Hard") if d in diff)
        out = [
            f"# {num} – {name}: Practice Questions",
            "",
            f"You finished [{name}]({stem}.md). Now solve these **{len(items)} problems** ({counts}). "
            "Each name opens the problem on LeetCode, where you can choose Java or Python.",
            "",
            "- ★ = in the **NeetCode 150** list. Search the name on [neetcode.io/practice](https://neetcode.io/practice) for a video solution.",
            "- **Hint**: cover it, try for 20 minutes first, then read it.",
            "",
            "> The levels group problems by the difficulty each kind of company usually asks, "
            "based on public interview experiences. They are not official company question lists.",
        ]
        n = 0
        for level in (1, 2, 3):
            rows = [(slug, hint) for lv, slug, hint in items if lv == level]
            if not rows:
                continue
            title, who = LEVELS[level]
            out += ["", f"## {title}", who, "", "| # | Problem | Difficulty | Hint |", "|---|---|---|---|"]
            for slug, hint in rows:
                n += 1
                star = " ★" if slug in NEETCODE_150 else ""
                c = cache[slug]
                out.append(f"| {n} | [{c['title']}](https://leetcode.com/problems/{slug}/){star} | {c['difficulty']} | {hint} |")
        out += [
            "",
            "## How to practise",
            "1. Say the brute force and its Big-O first.",
            f"2. Find the clue that points to {name.lower()}, then write the better solution.",
            "3. Dry-run it on the example before you submit.",
            "4. Mark the ones you couldn't solve and solve them again after 3 days.",
            "",
        ]
        text = "\n".join(out)
        for folder in FOLDERS:
            (folder / f"{stem}_practice.md").write_text(text, encoding="utf-8")
            topic = folder / f"{stem}.md"
            t = topic.read_text(encoding="utf-8")
            if MARK not in t:
                t = t.rstrip("\n") + (f"\n\n{MARK}\n**Next:** [{name}: practice questions]({stem}_practice.md), "
                                      f"{len(items)} LeetCode problems by level (Infosys/Accenture, Zoho, Google/Amazon).\n")
                topic.write_text(t, encoding="utf-8")
        total += len(items)
    print(f"{len(TOPICS)} practice pages x {len(FOLDERS)} folders, {total} problems, all verified on LeetCode")


if __name__ == "__main__":
    main()
