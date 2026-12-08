# AGENTS.md

## Scope

This guidance applies to `dragon-rider-webapi-gryphon-codex/src/test/java/org/dragonrider/web/api/test/it` and, where more specific guidance is absent, its descendants.

## Directory role

test Java package `org.dragonrider.web.api.test.it`.

## Local contents

- Files: `AbstractWebResourceTestIT.java`, `DRAGONRIDERResource2TestIT.java`, `FeatureResource2DeleteTestIT.java`, `FeatureResource2GetTestIT.java`, `FeatureResource2PostTestIT.java`, `FeatureResource2PutCreateTestIT.java`, `FeatureResource2PutUpdateAuth1TestIT.java`, `FeatureResource2PutUpdateAuth2TestIT.java`, `FeatureResource2PutUpdateGroup1TestIT.java`, `FeatureResource2PutUpdateGroup2TestIT.java`, `FeaturesResource2TestIT.java`, `GroupResourceTestIT.java`, `GroupsResourceGetTestIT.java`, `RelicVaultResource2TestIT.java`, `SecuredDRAGONRIDERResourceTestIT.java`, `SecuredJersey2Application.java`.

## Working rules

- Keep changes scoped to this directory and preserve existing APIs, resource names, package names, and file formats.
- Follow the surrounding Java or web conventions; do not reformat unrelated files.
- Add or update focused JUnit tests alongside the implementation they cover.
- Prefer existing fixture/base classes and test conventions over new parallel infrastructure.

## Verification

- Inspect the nearest POM and existing tests before changing behavior.
- Run the smallest relevant Maven test or syntax check, then expand validation only if needed.
