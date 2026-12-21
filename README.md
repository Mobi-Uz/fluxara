# Fluxara

**Tagline:** Deterministic task sequencing and reactive dependency resolution for Python 3.12.

Fluxara is a zero-dependency, lightweight execution engine designed to plan, schedule, and resolve complex dependency graphs with cycle detection, parallel execution tiers, and strict execution determinism.

## Installation

Place the `fluxara` package directly into your project or install it locally:

```bash
pip install .
```

## Usage

```python
from fluxara import Scheduler, Task

scheduler = Scheduler()
scheduler.add_task(Task("compile", lambda: "compiled"))
scheduler.add_task(Task("test", lambda: "tested", dependencies=["compile"]))

results = scheduler.execute()
print(results)
```

## Running Tests

```bash
python -m unittest discover -v
```