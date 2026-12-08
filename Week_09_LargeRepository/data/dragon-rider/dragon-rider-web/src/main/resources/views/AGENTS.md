# AGENTS.md

## Scope

This guidance applies to `dragon-rider-web/src/main/resources/views` and, where more specific guidance is absent, its descendants.

## Directory role

application resources under `views`.

## Local contents

- Files: `view-404.html`, `view-audit.html`, `view-featureUsage.html`, `view-features.html`, `view-header.html`, `view-home.html`, `view-infos.html`, `view-messages.html`, `view-modal-features.html`, `view-modal-home.html`, `view-modal-properties.html`, `view-navbar.html`, `view-properties.html`, `view-settings.html`, `view-timeSeries.html`.

## Working rules

- Keep changes scoped to this directory and preserve existing APIs, resource names, package names, and file formats.
- Follow the surrounding Java or web conventions; do not reformat unrelated files.
- Validate XML, JSON, CSS, HTML, or JavaScript syntax after edits.
- Preserve resource paths referenced by Java code or templates; do not edit vendored/minified assets unless required.

## Verification

- Inspect the nearest POM and existing tests before changing behavior.
- Run the smallest relevant Maven test or syntax check, then expand validation only if needed.
