"""Builds the Java methods-reference pages from the spec files in this folder.

Every example in a spec is compiled and run with the local JDK, and the real
result is written into the table, so no output in the notes is typed by hand.

Run:  python3 tools/methods_reference/gen.py
Output: 05_java/5_java_methods_reference/*.md

Spec format (one .spec file per page):
    @file 07_arraylist.md          output file name
    @imports java.util.*           extra imports (optional, one per line)
    any markdown line              copied to the page as it is
    @table                         start a method table
    @setup <java statement>        runs again before EACH row of the table
    sig ;; what it does ;; example
    sig ;; what it does ;; example ;; show
    @end                           end of the table

    "example" is a Java expression; the table shows its value.
    If "show" is given, "example" is a statement (ends with ;) and the table
    shows "show = <its value>" after the statement ran.
    A row whose sig starts with "+" continues the previous method (overload).
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent.parent / "05_java" / "5_java_methods_reference"

HELPER = r'''
    static String show(Object v) {
        if (v == null) return "null";
        if (v instanceof CharSequence s) return "\"" + s + "\"";
        if (v instanceof Character c) return "'" + c + "'";
        if (v instanceof Float f) return f + "f";
        if (v instanceof Long l) return l + "L";
        if (v.getClass().isArray()) {
            String t = java.util.Arrays.deepToString(new Object[] {v});
            return t.substring(1, t.length() - 1);
        }
        if (v instanceof java.util.Map.Entry<?, ?> e) return e.getKey() + "=" + e.getValue();
        return String.valueOf(v);
    }
    static void out(int i, String r) {
        System.out.println("ROW\t" + i + "\t" + r.replace("\\", "\\\\").replace("\n", "\\n").replace("\t", "\\t"));
    }
'''


def jstr(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def expand(spec_text):
    """@include FILE [OLD=NEW ...] pastes another file, with text replaced."""
    out = []
    for line in spec_text.splitlines():
        if line.startswith("@include "):
            name, *subs = line[9:].split()
            text = (HERE / name).read_text()
            for s in subs:
                old, new = s.split("=", 1)
                text = text.replace(old, new)
            out.extend(expand(text).splitlines())
        else:
            out.append(line)
    return "\n".join(out)


def parse(spec_text):
    spec_text = expand(spec_text)
    meta = {"imports": []}
    parts = []          # ("md", text) or ("table", {"setup": [...], "rows": [...]})
    md = []
    table = None
    for line in spec_text.splitlines():
        if table is not None:
            if line.strip() == "@end":
                parts.append(("table", table))
                table = None
            elif line.startswith("@setup "):
                table["setup"].append(line[7:])
            elif line.strip():
                cells = [c.strip() for c in line.split(";;")]
                if len(cells) not in (3, 4):
                    raise SystemExit("bad row: " + line)
                table["rows"].append(cells)
            continue
        if line.startswith("@file "):
            meta["file"] = line[6:].strip()
        elif line.startswith("@imports "):
            meta["imports"].append(line[9:].strip())
        elif line.strip() == "@table":
            parts.append(("md", "\n".join(md)))
            md = []
            table = {"setup": [], "rows": []}
        else:
            md.append(line)
    parts.append(("md", "\n".join(md)))
    return meta, parts


def run_java(meta, parts):
    body = []
    idx = 0
    for kind, part in parts:
        if kind != "table":
            continue
        setup = " ".join(part["setup"])
        for row in part["rows"]:
            code = row[2]
            if len(row) == 4:
                act = f"{code} out({idx}, {jstr(row[3] + ' = ')} + show({row[3]}));"
            else:
                act = f"out({idx}, show((Object) ({code})));"
            body.append(f"        try {{ {setup} {act} }} catch (Throwable t) "
                        f"{{ out({idx}, \"throws \" + t.getClass().getSimpleName()); }}")
            row.append(idx)
            idx += 1
    imports = "".join(f"import {i};\n" for i in ["java.util.*", "java.util.function.*",
                                                  "java.util.stream.*"] + meta["imports"])
    src = (imports + "\n@SuppressWarnings({\"unchecked\", \"deprecation\", \"removal\"})\n"
           "public class Gen {\n" + HELPER +
           "    public static void main(String[] args) throws Exception {\n" +
           "\n".join(body) + "\n    }\n}\n")
    d = Path(tempfile.mkdtemp())
    (d / "Gen.java").write_text(src)
    r = subprocess.run(["javac", "-nowarn", "-Xlint:none", "Gen.java"], cwd=d, capture_output=True, text=True)
    if r.returncode:
        lines = src.splitlines()
        for m in re.finditer(r"Gen\.java:(\d+): error: (.*)", r.stderr):
            n = int(m.group(1))
            print(f"  javac error: {m.group(2)}\n    {lines[n - 1].strip()[:220]}")
        raise SystemExit(f"compile failed for {meta['file']}")
    run = subprocess.run(["java", "Gen"], cwd=d, capture_output=True, text=True, timeout=120)
    results = {}
    for line in run.stdout.splitlines():
        if line.startswith("ROW\t"):
            _, i, val = line.split("\t", 2)
            results[int(i)] = val.replace("\\t", "\t").replace("\\n", "\n").replace("\\\\", "\\")
    return results


def cell(text):
    return text.replace("|", "\\|")


def code(text):
    text = text.replace("\n", " ⏎ ")
    return "`" + cell(text) + "`" if text else ""


def render(meta, parts, results):
    out = []
    for kind, part in parts:
        if kind == "md":
            out.append(part)
            continue
        rows = []
        if part["setup"]:
            rows += ["Each row below starts from this setup:", "", "```java"] + part["setup"] + ["```", ""]
        rows += ["| Method | What it does | Example | Result |", "|---|---|---|---|"]
        for row in part["rows"]:
            sig, desc, ex = row[0], row[1], row[2]
            res = results.get(row[-1], "(not run)")
            if sig.startswith("+"):
                sig = sig[1:].strip()
            rows.append(f"| {code(sig)} | {cell(desc)} | {code(ex)} | {code(res)} |")
        out.append("\n".join(rows))
    return "\n".join(out).rstrip() + "\n"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    only = sys.argv[1:]
    for spec in sorted(HERE.glob("[0-9]*.spec")):
        if only and not any(o in spec.name for o in only):
            continue
        meta, parts = parse(spec.read_text())
        results = run_java(meta, parts)
        total = sum(len(p["rows"]) for k, p in parts if k == "table")
        throws = sum(1 for v in results.values() if v.startswith("throws"))
        (OUT / meta["file"]).write_text(render(meta, parts, results))
        print(f"{meta['file']}: {total} examples run ({throws} show an exception)")


if __name__ == "__main__":
    main()
