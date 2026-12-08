# AGENTS.md

## Scope

This guidance applies to `dragon-rider-web/src/main/resources/static/js/jqplot/plugins` and, where more specific guidance is absent, its descendants.

## Directory role

application resources under `static/js/jqplot/plugins`.

## Local contents

- Files: `jqplot.BezierCurveRenderer.min.js`, `jqplot.barRenderer.min.js`, `jqplot.blockRenderer.min.js`, `jqplot.bubbleRenderer.min.js`, `jqplot.canvasAxisLabelRenderer.min.js`, `jqplot.canvasAxisTickRenderer.min.js`, `jqplot.canvasOverlay.min.js`, `jqplot.canvasTextRenderer.min.js`, `jqplot.categoryAxisRenderer.min.js`, `jqplot.ciParser.min.js`, `jqplot.cursor.min.js`, `jqplot.dateAxisRenderer.min.js`, `jqplot.donutRenderer.min.js`, `jqplot.dragable.min.js`, `jqplot.enhancedLegendRenderer.min.js`, `jqplot.funnelRenderer.min.js`, `jqplot.highlighter.min.js`, `jqplot.json2.min.js`, `jqplot.logAxisRenderer.min.js`, `jqplot.mekkoAxisRenderer.min.js`; ....

## Working rules

- Keep changes scoped to this directory and preserve existing APIs, resource names, package names, and file formats.
- Follow the surrounding Java or web conventions; do not reformat unrelated files.
- Validate XML, JSON, CSS, HTML, or JavaScript syntax after edits.
- Preserve resource paths referenced by Java code or templates; do not edit vendored/minified assets unless required.

## Verification

- Inspect the nearest POM and existing tests before changing behavior.
- Run the smallest relevant Maven test or syntax check, then expand validation only if needed.
