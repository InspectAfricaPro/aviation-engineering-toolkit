# Public API Policy

The primary public namespace is
`aviation_engineering_toolkit`. Public API stability applies to symbols
documented in the API reference and listed in package `__all__` exports.

## Compatibility

- The existing `tools.analysis` namespace remains supported as a compatibility
  interface.
- Existing public function names and positional signatures will not be removed
  in a minor release.
- A behavior or signature change that can break compatibility requires a
  deprecation period or a major release.
- Experimental functionality must be clearly marked as reference-only and is
  not covered by this stability guarantee.

## Deprecation

Deprecations should:

1. emit a documented warning;
2. identify a replacement when one exists;
3. remain available for at least one minor release; and
4. be recorded in the changelog.

Legacy reliability aliases emit `ToolkitDeprecationWarning` with the replacement
and removal horizon. Existing callers continue to receive their historical
behavior during the documented compatibility period.

The generated `api-inventory.json` records public names and signatures. CI
rejects accidental changes until maintainers intentionally update the inventory
and document compatibility impact.

## Versioning

Semantic versioning applies to documented public APIs:

- patch releases fix defects without intentional API changes;
- minor releases add compatible functionality; and
- major releases may remove or change incompatible APIs.
