# AGENTS.md

## Scope

This guidance applies to `dragon-rider-core/src/main/java/org/dragonrider/audit` and, where more specific guidance is absent, its descendants.

## Directory role

production Java package `org.dragonrider.audit`.

## Local contents

- Subdirectories: `chart`, `proxy`, `repository`.
- Files: `Event.java`, `EventBuilder.java`, `EventConstants.java`, `EventPublisher.java`, `EventQueryDefinition.java`, `EventRejectedExecutionHandler.java`, `EventSeries.java`, `EventWorker.java`, `MutableHitCount.java`, `PublisherThreadFactory.java`, `package-info.java`.

## Working rules

- Keep changes scoped to this directory and preserve existing APIs, resource names, package names, and file formats.
- Follow the surrounding Java or web conventions; do not reformat unrelated files.
- Preserve package structure, public API compatibility, license headers, and established exception/logging patterns.
- Add focused unit tests for behavior changes and run the containing Maven module tests.

## Verification

- Inspect the nearest POM and existing tests before changing behavior.
- Run the smallest relevant Maven test or syntax check, then expand validation only if needed.
