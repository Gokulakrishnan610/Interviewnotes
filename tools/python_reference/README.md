# Python methods reference generator

`gen.py` builds the "every function" pages of Core Python (`11_python/1_core_python/04, 05, 14, 18, 20, 21, 22`) from the `NN_*.spec` files here. It **runs every example**, so the Result column is always the real Python output.

```bash
python3 tools/python_reference/gen.py
```

## Spec format

| Line | Meaning |
|---|---|
| `@out <path>` | The page to write |
| `@setup <code>` | Code that runs before every row of the next table (several lines add up) |
| `\|> name \| what it does \| example` | One table row. The example is run in a fresh namespace after the setup |
| anything else | Copied to the page as Markdown |

The Result column shows the expression's value, what changed (`a = ...`), what was printed, or the exception raised. Edit a `.spec` file and run `gen.py` again; never edit the generated pages by hand.
