"""Builds the Python methods pages from NN_*.spec files.

A .spec file is Markdown with three extra kinds of line:

    @out 11_python/1_core_python/14_list_methods.md   where to write the page
    @setup a = [3, 1, 2]                               code every following row starts from
                                                       (several @setup lines add up; a new
                                                       table starts a fresh setup)
    |> name | what it does | example                   one table row

For each row the example is run in a fresh namespace after the setup, and the
Result column is filled in by Python itself:
    - an expression shows its value (repr),
    - if the example changed a setup variable, the new value is shown (a = ...),
    - anything printed is shown as "prints ...",
    - an exception is shown as "raises ErrorName".

Run:  python3 tools/python_reference/gen.py
"""
import contextlib
import io
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def cell(s):
    return s.replace("|", "\\|")


def code_cell(s):
    s = s.replace("|", "\\|")
    if "`" in s:
        return "`` " + s + " ``"
    return "`" + s + "`"


def run_row(setup, example):
    ns = {}
    exec(setup, ns)
    names = [n for n in ns if not n.startswith("__") and not callable(ns[n]) and type(ns[n]).__name__ != "module"]
    before = {n: repr(ns[n]) for n in names}
    out = io.StringIO()
    parts = []
    try:
        with contextlib.redirect_stdout(out):
            try:
                code = compile(example, "<ex>", "eval")
                value = eval(code, ns)
                is_expr = True
            except SyntaxError:
                exec(example, ns)
                value, is_expr = None, False
    except Exception as e:  # noqa: BLE001
        return f"raises {type(e).__name__}" + (f": {e}" if str(e) and len(str(e)) < 60 else "")
    changed = [n for n in names if repr(ns[n]) != before[n]]
    new = [n for n in ns if not n.startswith("__") and n not in before and not callable(ns[n]) and type(ns[n]).__name__ != "module"]
    printed = out.getvalue().rstrip("\n")
    if printed:
        parts.append("prints " + " / ".join(printed.split("\n")))
    if is_expr and value is None and not (changed or printed or new):
        return "None (nothing changed)"
    if is_expr and (value is not None or not (changed or printed)):
        parts.append(repr(value))
    for n in changed + new:
        if is_expr and value is not None:
            parts.append(f"{n} = {repr(ns[n])}")
        else:
            parts.append(f"{n} = {repr(ns[n])}")
    if is_expr and value is not None and changed:
        parts[parts.index(repr(value))] = "returns " + repr(value)
    return ", ".join(parts)


def build(spec):
    out_path, lines, setup, rows, in_table = None, [], [], [], False
    count = 0

    def flush():
        nonlocal rows
        if rows:
            if setup:
                lines.append("Each row starts from:\n\n```python\n" + "\n".join(setup) + "\n```\n")
            lines.append("| Function | What it does / when to use it | Example | Result |")
            lines.append("|---|---|---|---|")
            lines.extend(rows)
            lines.append("")
        rows = []

    for raw in spec.read_text(encoding="utf-8").split("\n"):
        if raw.startswith("@out "):
            out_path = ROOT / raw[5:].strip()
        elif raw.startswith("@setup"):
            if rows:
                flush()
                setup.clear()
            setup.append(raw[6:].strip())
        elif raw.startswith("|> "):
            name, what, example = [p.strip() for p in raw[3:].split(" | ", 2)]
            name = name.replace("\\|", "|")
            result = run_row("\n".join(setup), example)
            rows.append(f"| {code_cell(name)} | {cell(what)} | {code_cell(example)} | {code_cell(result)} |")
            count += 1
        else:
            if rows:
                flush()
                setup.clear()
            lines.append(raw)
    flush()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    print(f"{spec.name}: {count} examples -> {out_path.relative_to(ROOT)}")
    return count


total = sum(build(s) for s in sorted(HERE.glob("[0-9]*.spec")))
print("total examples:", total, "on Python", sys.version.split()[0])
