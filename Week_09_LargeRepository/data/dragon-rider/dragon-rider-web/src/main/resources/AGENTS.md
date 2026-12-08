# AGENTS.md

## Scope

This guidance applies to `dragon-rider-web/src/main/resources` and, where more specific guidance is absent, its descendants.

## Directory role

application and static resource root.

## Local contents

- Subdirectories: `META-INF`, `static`, `views`.
- Files: `dragon-rider-embedded.css`, `dragon-rider-embedded.js`, `dragon-rider-messages.properties`, `dragon-rider-messages_de.properties`, `dragon-rider-messages_en.properties`, `dragon-rider-messages_es.properties`, `dragon-rider-messages_fr.properties`, `dragon-rider-messages_ja.properties`, `dragon-rider-messages_pt_BR.properties`, `dragon-rider-monitoring.html`, `dragon-rider-template.html`, `dragon-rider.xml`, `jetty.xml`.

## Working rules

- Keep changes scoped to this directory and preserve existing APIs, resource names, package names, and file formats.
- Follow the surrounding Java or web conventions; do not reformat unrelated files.
- Use Maven and the nearest module POM to validate changes when executable code or resources are involved.
- Avoid unrelated generated, vendored, or build-output changes.

## Verification

- Inspect the nearest POM and existing tests before changing behavior.
- Run the smallest relevant Maven test or syntax check, then expand validation only if needed.
