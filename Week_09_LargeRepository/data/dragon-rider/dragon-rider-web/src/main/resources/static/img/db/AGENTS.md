# AGENTS.md

## Scope

This guidance applies to `dragon-rider-web/src/main/resources/static/img/db` and, where more specific guidance is absent, its descendants.

## Directory role

application resources under `static/img/db`.

## Local contents

- Files: `db-council-seal.png`, `db-dragon-hoard.png`, `db-ember-forge.png`, `db-ember-ledger.png`, `db-eureka.png`, `db-goblin-vault.png`, `db-guild-charter.png`, `db-inmemory.png`, `db-jdbc.png`, `db-jhipster.png`, `db-knot-weaver.png`, `db-maria.png`, `db-mongo.png`, `db-oracle.png`, `db-phoenix-nest.png`, `db-phoenix-vault.png`, `db-postgres.png`, `db-raven-roost.png`, `db-sorceress-chronicle.png`, `db-sqlserver.png`; ....

## Working rules

- Keep changes scoped to this directory and preserve existing APIs, resource names, package names, and file formats.
- Follow the surrounding Java or web conventions; do not reformat unrelated files.
- Validate XML, JSON, CSS, HTML, or JavaScript syntax after edits.
- Preserve resource paths referenced by Java code or templates; do not edit vendored/minified assets unless required.

## Verification

- Inspect the nearest POM and existing tests before changing behavior.
- Run the smallest relevant Maven test or syntax check, then expand validation only if needed.
