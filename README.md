# Interview Notes

Interview preparation notes: Core Java, DSA patterns, OOP, Java interview questions, Python (core, every built-in method, DSA and interview questions), JavaScript and React questions, design patterns (LLD), SQL and databases, CS fundamentals, and HR preparation.

Live site: https://notes.gokulakrishnank.in

## How it works
- Every note is a Markdown file in a numbered folder (`05_java/`, `06_lld_design_patterns/`, ...).
- `build_website.py` packs all notes into `website/content.js`. The site in `website/` reads that file and works offline after the first visit.
- Vercel runs `python3 build_website.py` on every push to `main` and publishes the `website/` folder (see `vercel.json`).

## Updating
1. Edit or add a `.md` file. For a new folder, add one line to `SECTIONS` in `build_website.py`.
2. Optional, to preview locally: `python3 build_website.py`, then open `website/index.html` through any local server.
3. Commit and push. Vercel rebuilds and deploys automatically.
