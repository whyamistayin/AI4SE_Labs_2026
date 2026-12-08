# AGENTS.md

## Scope

This guidance applies to `dragon-rider-webapi-gryphon-codex/src/test/java/org/dragonrider/web/api/test` and, where more specific guidance is absent, its descendants.

## Directory role

test Java package `org.dragonrider.web.api.test`.

## Local contents

- Subdirectories: `embedded`, `filter`, `it`.
- Files: `ApiKeyBeanTest.java`, `Base64EncodingTest.java`, `JacksonMarshallingTest.java`, `SampleDragonRiderJersey2Application.java`.

## Working rules

- Keep changes scoped to this directory and preserve existing APIs, resource names, package names, and file formats.
- Follow the surrounding Java or web conventions; do not reformat unrelated files.
- Add or update focused JUnit tests alongside the implementation they cover.
- Prefer existing fixture/base classes and test conventions over new parallel infrastructure.

## Verification

- Inspect the nearest POM and existing tests before changing behavior.
- Run the smallest relevant Maven test or syntax check, then expand validation only if needed.
