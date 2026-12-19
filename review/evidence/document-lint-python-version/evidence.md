# Recorded evidence — Document the Python 3.10 requirement for make lint

Question: Should the contributor docs state that make lint needs Python 3.10 or later, or should the mypy plugin annotation be made 3.9-compatible?

## FND-034204 — The lint instructions omit that the mypy plugin needs Python 3.10

- Severity: **informational** · Reviews: 3
- Full record: [FND-034204](https://shrincs.review/findings/FND-034204/)

make lint loads tools/mypy_plugin.py, which needs CPython 3.10 to import (Callable[...] | None annotation). tests/README.md and CONTRIBUTING.md name no version, and CI never runs lint. Earlier records cover the 3.9 module and 3.11 test minimums.

### What is happening

`make lint` runs `mypy` ([`Makefile` L22-23](https://github.com/SHRINCS/shrincs-bip/blob/4a01ad55578d83931ffa4b29f6a8931691725a12/Makefile#L22-L23), blob `b29c102681ef7b18cc444eae566c8bb1cf14e3ed`). [`.mypy.ini` L1-2](https://github.com/SHRINCS/shrincs-bip/blob/4a01ad55578d83931ffa4b29f6a8931691725a12/.mypy.ini#L1-L2) (blob `a7f4202a010476d68a53ab0dc4642c3e9c72bb06`) loads `tools/mypy_plugin.py` and sets no Python version. In that plugin, [L30](https://github.com/SHRINCS/shrincs-bip/blob/4a01ad55578d83931ffa4b29f6a8931691725a12/tools/mypy_plugin.py#L28-L41) declares the return type of `get_type_analyze_hook` as `Callable[[AnalyzeTypeContext], Type] | None`, with `Callable` imported from `collections.abc`. Python evaluates that annotation when it runs the class body, so loading the plugin evaluates the `|` on a parameterized `collections.abc.Callable`. That operation needs CPython 3.10 (PEP 604). On 3.9 the load stops with a `TypeError` (on 3.9.6 the message was `unsupported operand type(s) for |: '_CallableGenericAlias' and 'NoneType'`).

The only workflow ([`.github/workflows/tests.yml` L11-18](https://github.com/SHRINCS/shrincs-bip/blob/4a01ad55578d83931ffa4b29f6a8931691725a12/.github/workflows/tests.yml#L11-L18), blob `47b5d75815515a4aa84a91c0e498757cbd386706`) runs `python3 -m unittest discover -s tests -t .` in `python:3.13-slim` and has no lint step, so CI never loads the plugin.

### Why it matters

A reader who follows the guides on an older Python 3 gets a `TypeError` from the lint step if mypy runs on 3.9. The error is loud and no computed value changes. The Python that runs mypy comes from the reader's mypy installation, not from `PYTHON` in the Makefile.
