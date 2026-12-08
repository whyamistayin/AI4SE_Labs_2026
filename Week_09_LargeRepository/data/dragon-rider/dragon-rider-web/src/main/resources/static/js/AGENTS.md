# AGENTS.md

## Scope

This guidance applies to `dragon-rider-web/src/main/resources/static/js` and, where more specific guidance is absent, its descendants.

## Directory role

application resources under `static/js`.

## Local contents

- Subdirectories: `jqplot`, `jquery`.
- Files: `base.js`, `bootstrap-datetimepicker.min.js`, `bootstrap.js`, `dragon-rider-client.js`, `dragon-rider.js`, `jquery.dataTables.min.js`.

## Working rules

- Keep changes scoped to this directory and preserve existing APIs, resource names, package names, and file formats.
- Follow the surrounding Java or web conventions; do not reformat unrelated files.
- Validate XML, JSON, CSS, HTML, or JavaScript syntax after edits.
- Preserve resource paths referenced by Java code or templates; do not edit vendored/minified assets unless required.

## Verification

- Inspect the nearest POM and existing tests before changing behavior.
- Run the smallest relevant Maven test or syntax check, then expand validation only if needed.
