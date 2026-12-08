# AGENTS.md

## Scope

This guidance applies to the repository root and all directories below it.

## Directory role

The parent Maven repository for the Dragon Rider feature-flipping project. It aggregates the core framework, integrations, web/API modules, utilities, security support, strategies, and persistence modules.

## Working rules

- Use Maven as the build and test system; the Java version is configured in `.java-version` and the reactor is defined in `pom.xml`.
- Run `mvn test` for the full reactor or `mvn -pl <module> -am test` for a focused module and its dependencies.
- Preserve existing public APIs, Maven coordinates, license headers, package names, resource paths, and test conventions.
- Prefer the narrowest relevant module and test class for validation, then expand to the full module if needed.
- Do not edit vendored, generated, or minified assets unless the task specifically requires it.

## Verification

- Inspect the nearest module POM and existing tests before changing behavior.
- Run the smallest relevant Maven test or syntax check, then run broader validation only if the change warrants it.
