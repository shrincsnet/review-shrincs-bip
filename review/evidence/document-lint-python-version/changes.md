# Changes and sources — Document the Python 3.10 requirement for make lint

tools/mypy_plugin.py uses a Callable[...] | None annotation that needs CPython 3.10 to import, but the docs name no version and CI never runs lint. Add the requirement to the docs or switch to typing.Optional.

| File | Reason | Findings |
| --- | --- | --- |
| `tests/README.md` | State that the type-checking command needs Python 3.10 or later with a compatible mypy. | [FND-034204](https://shrincs.review/findings/FND-034204/) |
| `CONTRIBUTING.md` | Tell contributors that make lint requires Python 3.10 or later with a compatible mypy. | [FND-034204](https://shrincs.review/findings/FND-034204/) |