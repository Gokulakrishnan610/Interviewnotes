# Methods reference generator

`gen.py` turns the `.spec` files here into `05_java/5_java_methods_reference/*.md`. It compiles and runs every example with the local JDK and writes the real result into the tables. The file format is described at the top of `gen.py`.

```bash
python3 tools/methods_reference/gen.py            # all pages
python3 tools/methods_reference/gen.py string     # only specs whose name contains "string"
```

`_builder_tables.inc` is shared by the StringBuilder and StringBuffer pages (`@include ... StringBuilder=StringBuffer`).
