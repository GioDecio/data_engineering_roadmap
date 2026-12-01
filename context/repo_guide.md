# Repo guide

Commands, layout and test conventions of this repository.

## Commands

```bash
uv sync                                    # everything, PySpark included (main dependency)
uv run pytest tests/                       # full suite; needs Java, since conftest starts Spark
uv run pytest tests/test_stairway_to_heaven.py -k encoded_language   # single test / case
uv run pytest tests/ --benchmark-enable    # compare implementations' speed (off by default)
uv run python -m pyspark_playground._22_daily_stock.solution         # run an exercise's __main__ demo
cd sql_lab/pgsql_lab && make start | stop | reset                    # Postgres lab (own pyproject)
```

Python 3.11 is pinned in `.python-version` (required by PySpark 3.5.5).
Formatter: black. `Dockerfile.pyspark` bundles Java 21 for isolated runs.
Note: `README.md` and `Dockerfile.pyspark` use `uv sync --group pyspark`, but no
such group exists in `pyproject.toml`, so that command fails; plain `uv sync` works.

## Architecture

```
context/                   # imported by CLAUDE.md: current_week.md (→ weekly_plans/<monday>.md),
                           #   teaching_rules.md, repo_guide.md (this file); roadmap.md (not imported)
data_structures_and_algorithms/
  stairway_to_heaven/      # PLAN.md (exercise list + 4-step method, in Italian), problems/_N_name.py
  leet_code/, data_structures/, practice/, book/, exercise_with_ai/
pyspark_playground/        # _<n>_<e|m|h>_<name>/solution.py, core/ (Spark DI), datasets/
sql_lab/pgsql_lab/         # Postgres playground (Docker compose + Makefile)
tests/                     # test_*.py + params_*.py (test data kept separate)
scratch/                   # throwaway experiments
```

- **Tests import through package re-exports.** `stairway_to_heaven/__init__.py`
  does `from .problems import *`; `pyspark_playground/__init__.py` re-exports
  each exercise explicitly. A new exercise is invisible to tests until added there.
- **Params modules are imported by bare name** (`import params_stairway`): this
  works because `tests/` has no `__init__.py`. `pythonpath = ["."]` makes the
  packages importable from the repo root.
- **Implementations are parametrized side by side**:
  `@pytest.mark.parametrize("func", [a, b])` or `("method_name", [...])` + `getattr`,
  stacked with the cases. Use `pytest.param(..., id="name")` so `-k name`
  selects one case. Tests call `benchmark(func, ...)` (disabled by default).
- **PySpark DI** (`pyspark_playground/core/`): `SparkRuntime` lazily resolves one
  SparkSession per process (instance → class cache → active session → builder)
  plus a loguru logger; `SparkBase` exposes `self.spark` / `self.logger`. Newer
  exercises are `ExN(SparkBase)` classes taking `runtime=` keyword-only; older
  ones are plain functions over DataFrames. `tests/conftest.py` provides
  session-scoped `spark` and `runtime` fixtures. `core/utils.show` uses
  Databricks `display()` when available, else `df.show()`.
- `exercise_with_ai/` keeps tests next to the solution and imports by bare
  module name; run pytest from that directory.
- Never read or print `.env`.
