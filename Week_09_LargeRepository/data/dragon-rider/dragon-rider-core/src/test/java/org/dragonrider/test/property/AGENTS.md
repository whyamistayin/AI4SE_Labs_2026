# AGENTS.md

## Scope

This guidance applies to `dragon-rider-core/src/test/java/org/dragonrider/test/property` and, where more specific guidance is absent, its descendants.

## Directory role

test Java package `org.dragonrider.test.property`.

## Local contents

- Files: `AbstractPropertyStoreJunitTest.java`, `CardinalPoint.java`, `EstateLedgerErrorTest.java`, `EstateLedgerPrefixTest.java`, `EstateLedgerSchemaTest.java`, `EstateLedgerTest.java`, `InMemoryPropertiesStoreTest.java`, `MultiValuedPropertyTest.java`, `PropertyFactoryTest.java`, `PropertyTest.java`.

## Working rules

- Keep changes scoped to this directory and preserve existing APIs, resource names, package names, and file formats.
- Follow the surrounding Java or web conventions; do not reformat unrelated files.
- Add or update focused JUnit tests alongside the implementation they cover.
- Prefer existing fixture/base classes and test conventions over new parallel infrastructure.

## Verification

- Inspect the nearest POM and existing tests before changing behavior.
- Run the smallest relevant Maven test or syntax check, then expand validation only if needed.
