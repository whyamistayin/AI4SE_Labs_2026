# AGENTS.md

## Scope

This guidance applies to `dragon-rider-herald-hall/src/license` and, where more specific guidance is absent, its descendants.

## Directory role

license header and Apache license source area.

## Local contents

- Files: `header.ftl`, `licenses.properties`.

## Working rules

- Keep changes scoped to this directory and preserve existing APIs, resource names, package names, and file formats.
- Follow the surrounding Java or web conventions; do not reformat unrelated files.
- Use Maven and the nearest module POM to validate changes when executable code or resources are involved.
- Avoid unrelated generated, vendored, or build-output changes.

## Verification

- Inspect the nearest POM and existing tests before changing behavior.
- Run the smallest relevant Maven test or syntax check, then expand validation only if needed.
