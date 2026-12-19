# Reproduction — Document the Python 3.10 requirement for make lint

Pinned source commit: `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` (`SHRINCS/shrincs-bip`).

## Files changed

- `CONTRIBUTING.md`
- `tests/README.md`

## Cited source locations

- `tools/mypy_plugin.py:28-41` (`ValueTypesPlugin.get_type_analyze_hook, plugin`) — FND-034204

## Suggested fix for FND-034204

Add to both guides: "Run `make lint` with a compatible mypy installed under Python 3.10 or later, which the repository's plugin requires." Or write the return annotation with `typing.Optional` so the plugin imports on 3.9.
