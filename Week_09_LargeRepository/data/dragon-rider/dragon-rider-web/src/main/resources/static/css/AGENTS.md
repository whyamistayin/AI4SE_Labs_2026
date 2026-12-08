# AGENTS.md

## Scope

This guidance applies to `dragon-rider-web/src/main/resources/static/css` and, where more specific guidance is absent, its descendants.

## Directory role

application resources under `static/css`.

## Local contents

- Files: `bootstrap-datetimepicker.min.css`, `bootstrap-responsive.min.css`, `bootstrap.min.css`, `dashboard.css`, `font-awesome-3.2.1.css`, `jquery.dataTables.min.css`, `style.css`.

## Working rules

- Keep changes scoped to this directory and preserve existing APIs, resource names, package names, and file formats.
- Follow the surrounding Java or web conventions; do not reformat unrelated files.
- Validate XML, JSON, CSS, HTML, or JavaScript syntax after edits.
- Preserve resource paths referenced by Java code or templates; do not edit vendored/minified assets unless required.

## Verification

- Inspect the nearest POM and existing tests before changing behavior.
- Run the smallest relevant Maven test or syntax check, then expand validation only if needed.
