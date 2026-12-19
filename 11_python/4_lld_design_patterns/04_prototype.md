# 04 – Prototype Pattern

**Family:** Creational · **Practice:** [NeetCode – Prototype](https://neetcode.io/problems/prototype/question)

## Real-world scenarios
> **In short:** use a Prototype when making a new object **from scratch is costly or complex**, but **copying** a ready one is easy.

1. **Document or email templates.** Copy the "offer letter" template, then change the name and salary.
2. **Game enemies.** One fully loaded "orc" (graphics, stats) is copied for every orc on the map.
3. **Test data.** A base user object is copied and tweaked for each test.
4. **Undo history.** Save a copy of the state before each change.

## 1. The problem
Building the object again means repeating slow work (reading files, database calls), and the caller must know every detail of how it was set up.

## 2. The idea
> **Prototype:** create new objects by **copying an existing object** (the prototype), then change what's different.

```mermaid
classDiagram
    class Prototype {
        <<abstract>>
        +clone() Prototype
    }
    class Document {
        +title str
        +sections list
        +clone() Document
    }
    Prototype <|-- Document
    class Registry {
        -templates dict
        +add(name, proto)
        +make(name) Prototype
    }
    Registry o-- Prototype
```

## 3. Shallow vs deep copy (the key interview point)
- **Shallow copy** (`copy.copy`): a new outer object, but its lists and dicts are **shared** with the original.
- **Deep copy** (`copy.deepcopy`): everything is copied, so the copy is fully independent.

```python
import copy

class Document:
    def __init__(self, title, sections):
        self.title = title
        self.sections = sections

base = Document("Offer letter", ["Intro", "Salary"])
shallow = copy.copy(base)
deep = copy.deepcopy(base)
shallow.title = "Shallow copy"           # a new string for this object only
shallow.sections.append("Joining date")  # but the list is shared!
print(base.title, base.sections)
print(deep.sections)
```

Output:

```text
Offer letter ['Intro', 'Salary', 'Joining date']
['Intro', 'Salary']
```

## 4. Classic code: `clone()` and a prototype registry

```python
import copy

class Enemy:
    def __init__(self, kind, hp, weapons):
        print(f"  (slow) loading {kind} model and sounds...")
        self.kind, self.hp, self.weapons = kind, hp, weapons
        self.x = self.y = 0

    def clone(self):
        return copy.deepcopy(self)       # no slow loading again

    def __repr__(self):
        return f"{self.kind}(hp={self.hp}, at=({self.x},{self.y}), weapons={self.weapons})"

class EnemyRegistry:
    def __init__(self):
        self._protos = {}
    def add(self, name, proto):
        self._protos[name] = proto
    def make(self, name, **changes):
        obj = self._protos[name].clone()
        for k, v in changes.items():
            setattr(obj, k, v)
        return obj

reg = EnemyRegistry()
print("Loading prototypes once:")
reg.add("orc", Enemy("orc", 100, ["axe"]))
reg.add("archer", Enemy("archer", 60, ["bow"]))
a = reg.make("orc", x=5, y=2)
b = reg.make("orc", x=9, y=1, hp=150)
b.weapons.append("shield")
print(a)
print(b)
print(reg.make("archer"))
```

Output:

```text
Loading prototypes once:
  (slow) loading orc model and sounds...
  (slow) loading archer model and sounds...
orc(hp=100, at=(5,2), weapons=['axe'])
orc(hp=150, at=(9,1), weapons=['axe', 'shield'])
archer(hp=60, at=(0,0), weapons=['bow'])
```

The slow constructor ran only twice (for the prototypes); every enemy after that is a fast copy. Because `clone` uses `deepcopy`, adding a shield to `b` didn't change `a`.

## 5. Customising a copy: `__copy__` and `__deepcopy__`
You can control what gets copied, for example sharing a heavy read-only object but copying the rest:

```python
import copy

class Sprite:
    def __init__(self, image, position):
        self.image = image                # big and read-only: share it
        self.position = position          # must be separate per copy

    def __deepcopy__(self, memo):
        return Sprite(self.image, copy.deepcopy(self.position, memo))

img = ["...huge pixel data..."]
s1 = Sprite(img, [0, 0])
s2 = copy.deepcopy(s1)
s2.position[0] = 10
print(s1.position, s2.position, s1.image is s2.image)
```

Output:

```text
[0, 0] [10, 0] True
```

## 6. When to use it

| Pros | Cons |
|---|---|
| Skips costly set-up | Deep copies of big or cyclic objects can be slow |
| New variations without new subclasses | Must choose shallow vs deep carefully |
| Hides how the object was built | Objects holding files or sockets can't be copied safely |

**In Python itself:** `copy.copy`, `copy.deepcopy`, `list.copy()`, `dict.copy()`, `set.copy()`, and `dataclasses.replace(obj, field=new)` (copy with changes).

## 7. Interview questions
1. **Shallow vs deep copy?** Shallow shares inner objects; deep copies everything recursively.
2. **How do you implement `clone` in Python?** `copy.deepcopy(self)`, or define `__copy__`/`__deepcopy__` for custom rules.
3. **What is `memo` in `__deepcopy__`?** A dict of objects already copied, so shared and cyclic references are copied only once.
4. **Prototype vs Builder?** Copy an existing object vs build a new one step by step.

## 8. Try yourself
1. Make an `OfferLetter` prototype and create letters for three candidates with different names and salaries.
2. Use `dataclasses.replace` to make a copy of a frozen dataclass with one field changed.
