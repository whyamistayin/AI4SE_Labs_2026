# AGENTS.md

## Scope

This guidance applies to `dragon-rider-core/src/main/resources` and, where more specific guidance is absent, its descendants.

## Directory role

application and static resource root.

## Local contents

- Files: `dragon-rider-1.2.0.xsd`, `dragon-rider-1.3.0.xsd`, `dragon-rider-1.4.0.xsd`, `dragon-rider-1.5.xsd`, `dragon-rider-1.6.xsd`, `schema-ddl-db2.sql`, `schema-ddl.sql`, `schema-drop.sql`.

## Working rules

- Keep changes scoped to this directory and preserve existing APIs, resource names, package names, and file formats.
- Follow the surrounding Java or web conventions; do not reformat unrelated files.
- Use Maven and the nearest module POM to validate changes when executable code or resources are involved.
- Avoid unrelated generated, vendored, or build-output changes.

## Verification

- Inspect the nearest POM and existing tests before changing behavior.
- Run the smallest relevant Maven test or syntax check, then expand validation only if needed.
