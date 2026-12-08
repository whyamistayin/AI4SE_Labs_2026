# AGENTS.md

## Scope

This guidance applies to `dragon-rider-core/src/test/resources` and, where more specific guidance is absent, its descendants.

## Directory role

test resource root.

## Local contents

- Files: `applicationContext.xml`, `ddl-prefix-data.sql`, `ddl-prefix-schema.sql`, `dragon-rider-parser-all.xml`, `dragon-rider-parser-features.xml`, `dragon-rider-parser-properties.xml`, `dragon-rider.xml`, `ff-invalidstore.sql`, `ff-store.sql`, `logback.xml`, `named-schema-ddl.sql`, `schemanamed-ff-store.sql`, `test-clientFilterStrategy.xml`, `test-expressionFlipStategy-ok.xml`, `test-feature-ko1.xml`, `test-feature-ko2.xml`, `test-feature-ko3.xml`, `test-feature-ko4.xml`, `test-feature-ko5.xml`, `test-feature-ko6.xml`; ....

## Working rules

- Keep changes scoped to this directory and preserve existing APIs, resource names, package names, and file formats.
- Follow the surrounding Java or web conventions; do not reformat unrelated files.
- Add or update focused JUnit tests alongside the implementation they cover.
- Prefer existing fixture/base classes and test conventions over new parallel infrastructure.

## Verification

- Inspect the nearest POM and existing tests before changing behavior.
- Run the smallest relevant Maven test or syntax check, then expand validation only if needed.
