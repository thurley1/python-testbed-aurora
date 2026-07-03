# python-testbed (Aurora Labs pipeline)

A small, fictional data-science pipeline used as a **parsed fixture** for StormBoard's Python
structural parser (Spec 175) — parallel to `rpg-testbed/` and `testedness-testbed/`. It is **not**
part of `StormBoard.slnx` and is never compiled by the .NET build; it exists only to be ingested by
`PythonCodeParser` in `PythonTestbedIntegrationTests`.

Deliberately exercises: class inheritance (`Loader` → `CsvLoader`/`JsonLoader`, `BaseModel` →
`Regressor`), a constructor (`__init__`), module-level functions (`detect_format`), a branchy method
(`Normalizer.normalize` — for the indent-aware complexity path), a decorator (`@staticmethod`), an
`async def`, cross-module coupling (`pipeline.py` uses ingest/transform/model), and a pytest test module.

Mirrored to the public `thurley1` GitHub testbed for live git-ingestion verification.
