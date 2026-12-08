# AGENTS.md

## Scope

This guidance applies to `dragon-rider-store-titan-hold-griffin-seal` and, where more specific guidance is absent, its descendants.

## Directory role

the `dragon-rider-store-titan-hold-griffin-seal` Maven module: the `dragon-rider-store-titan-hold-griffin-seal` Maven module.

## Local contents

- Subdirectories: `src`.
- Files: `pom.xml`.

## Working rules

- Keep changes scoped to this directory and preserve existing APIs, resource names, package names, and file formats.
- Follow the surrounding Java or web conventions; do not reformat unrelated files.
- Build this module with `mvn -pl dragon-rider-store-titan-hold-griffin-seal -am test` from the repository root.
- Run the narrowest relevant test class before running broader module tests.
- Preserve the module boundary and declare dependencies in this module POM only when genuinely local.

## Verification

- Inspect the nearest POM and existing tests before changing behavior.
- Run the smallest relevant Maven test or syntax check, then expand validation only if needed.
