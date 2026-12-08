#!/usr/bin/env python3
"""Generate fuller, repository-grounded answers and record Copilot SDK usage.

Requires Python 3.11+ and microsoft-copilot-sdk:
    python -m pip install microsoft-copilot-sdk
Run from any directory:
    python collect_detailed_answers.py
"""

from __future__ import annotations

import argparse
import asyncio
import csv
import json
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from copilot import CopilotClient, RuntimeConnection


TASK_DIR = Path(__file__).resolve().parent
WEEK_DIR = TASK_DIR.parent.parent
REPOSITORY_ROOT = WEEK_DIR.parent
DRAGON_RIDER_ROOT = WEEK_DIR / "data" / "dragon-rider"
DEFAULT_QUESTIONS = WEEK_DIR / "data" / "questions.csv"
DEFAULT_OUTPUT = TASK_DIR / "task_2_answers_metrics.json"

EVIDENCE = {
    1: [
        ("dragon-rider-web/src/main/java/org/dragonrider/web/embedded/HeraldServlet.java", 97, 135),
        ("dragon-rider-core/src/main/java/org/dragonrider/web/RuneProvider.java", 20, 39),
    ],
    2: [
        ("dragon-rider-core/src/main/java/org/dragonrider/core/ToggleDoctrine.java", 26, 61),
        ("dragon-rider-core/src/main/java/org/dragonrider/core/ToggleContext.java", 33, 118),
        ("dragon-rider-core/src/main/java/org/dragonrider/strategy/ClientFilterStrategy.java", 30, 96),
        ("dragon-rider-core/src/main/java/org/dragonrider/strategy/RevolvingDoctrine.java", 27, 62),
        ("dragon-rider-core/src/main/java/org/dragonrider/core/Feature.java", 305, 325),
        ("dragon-rider-core/src/main/java/org/dragonrider/core/Feature.java", 390, 410),
        ("dragon-rider-core/src/main/java/org/dragonrider/core/RelicVault.java", 58, 100),
        ("dragon-rider-core/src/main/java/org/dragonrider/property/Property.java", 200, 230),
        ("dragon-rider-core/src/main/java/org/dragonrider/DragonRider.java", 170, 190),
    ],
    3: [
        ("dragon-rider-web/src/main/resources/static/css/style.css", 24, 72),
        ("dragon-rider-web/src/main/resources/views/view-header.html", 14, 33),
        ("dragon-rider-web/src/main/resources/views/view-features.html", 28, 54),
        ("dragon-rider-web/pom.xml", 1, 24),
    ],
    4: [
        ("dragon-rider-core/src/main/java/org/dragonrider/DragonRider.java", 520, 545),
        ("dragon-rider-core/src/main/java/org/dragonrider/DragonRider.java", 770, 785),
        ("dragon-rider-store-willow-ledger/src/main/java/org/dragonrider/willowledger/store/TreasuryLedger.java", 395, 425),
        ("dragon-rider-store-willow-ledger/src/main/java/org/dragonrider/willowledger/store/CustodyLedger.java", 208, 230),
        ("dragon-rider-store-willow-ledger/src/main/java/org/dragonrider/willowledger/store/AuditLedger.java", 84, 101),
        ("dragon-rider-core/src/main/java/org/dragonrider/store/JdbcQueryBuilder.java", 148, 230),
    ],
}

QUESTION_GUIDANCE = {
    1: (
        "Explain why the field is null, showing how the servlet's reflective "
        "construction bypasses Spring. Give the preferred integration that obtains "
        "the provider from the existing WebApplicationContext, preserving the "
        "runeprovider init-param by resolving its class and calling getBean(providerClass), "
        "including the required context initialization and bean configuration. Also describe the smaller "
        "SpringBeanAutowiringSupport workaround if the library servlet cannot be "
        "changed, and its limitations. Warn against creating a second context."
    ),
    2: (
        "Offer a concrete per-application design, not just a schema redesign. The "
        "The feature's global enabled bit must stay on; a custom ToggleDoctrine "
        "can read a grantedApplications custom property and compare it with a trusted "
        "applicationName in ToggleContext. Use the actual API names in the evidence: "
        "ToggleContext.addValue/getString, RelicVault.read/update, Feature.setToggleDoctrine, "
        "and Feature.getCustomProperties. Include code that attaches and persists the "
        "strategy on the feature, then calls DragonRider.check with context; don't leave "
        "undefined placeholder methods. Explain default-deny, how to configure the string "
        "allow-list, and the distinction between rollout targeting and independently "
        "editable per-app flag states; mention scoped stores or a composite key only for "
        "the latter."
    ),
    3: (
        "Identify the actual stylesheet and table markup in this version of the "
        "repository. Explain the existing .table display/overflow rule and how to "
        "confirm it in browser DevTools. Give a targeted CSS override for the "
        "feature table, a responsive alternative if horizontal scrolling is wanted, "
        "and durable dependency-customization options (fork/rebuild or verified "
        "resource override). Warn not to edit Maven's cached JAR."
    ),
    4: (
        "Distinguish autoCreate(true) (missing feature records) from createSchema() "
        "(database tables). Give a Kotlin configuration example that assigns all "
        "three datasource-backed stores and calls createSchema after configuration. "
        "Explain why permissions/database selection and the generated DDL should be "
        "checked if BadSqlGrammarException persists, and note the unused driverClass."
    ),
}


def load_questions(path: Path) -> list[str]:
    with path.open(encoding="utf-8-sig", newline="") as source:
        rows = list(csv.reader(source))
    if not rows or not rows[0] or not rows[0][0].strip().lower().startswith("question"):
        raise ValueError(f"Expected a Question header in {path}")
    questions = [row[0].strip() for row in rows[1:] if row and row[0].strip()]
    if len(questions) != 4:
        raise ValueError(f"Expected four questions, found {len(questions)}")
    return questions


def read_evidence(question_id: int) -> str:
    sections = []
    for relative_path, first_line, last_line in EVIDENCE[question_id]:
        path = DRAGON_RIDER_ROOT / relative_path
        lines = path.read_text(encoding="utf-8").splitlines()
        if first_line < 1 or last_line > len(lines):
            raise ValueError(f"Invalid evidence line range for {path}")
        excerpt = "\n".join(
            f"L{line_number}: {lines[line_number - 1]}"
            for line_number in range(first_line, last_line + 1)
        )
        sections.append(f"Source: {relative_path}\n{excerpt}")
    return "\n\n".join(sections)


def event_data_as_dict(data: Any) -> dict[str, Any]:
    if isinstance(data, dict):
        return data
    to_dict = getattr(data, "to_dict", None)
    if callable(to_dict):
        return to_dict()
    raise TypeError(f"Cannot serialize Copilot SDK event data of type {type(data).__name__}")


def usage_summary(data: Any) -> dict[str, Any]:
    payload = event_data_as_dict(data)
    fields = {
        "model": "model",
        "initiator": "initiator",
        "input_tokens": "inputTokens",
        "output_tokens": "outputTokens",
        "cache_read_tokens": "cacheReadTokens",
        "cache_write_tokens": "cacheWriteTokens",
        "reasoning_tokens": "reasoningTokens",
        "model_call_duration_ms": "duration",
        "time_to_first_token_ms": "timeToFirstTokenMs",
    }
    return {
        output_key: payload[source_key]
        for output_key, source_key in fields.items()
        if payload.get(source_key) is not None
    }


def sum_reported(events: list[dict[str, Any]], key: str) -> int | float | None:
    values = [event.get(key) for event in events]
    if not values or any(not isinstance(value, (int, float)) for value in values):
        return None
    return sum(values)


def build_prompt(question_id: int, question: str) -> str:
    return f"""Write a complete, practical answer to this software question.

Quality requirements:
- Give a clear diagnosis and explain the underlying mechanism, not only a one-line fix.
- Follow the question-specific guidance below. Include usable code/configuration where appropriate.
- Explain important setup assumptions, trade-offs, and how to verify the fix.
- Use only APIs and facts supported by the evidence or established framework behavior.
- Cite repository sources using the supplied paths and line numbers. Distinguish facts from assumptions.
- Aim for a useful answer of roughly 350-550 words; avoid filler.
- Do not modify files.

Question-specific guidance:
{QUESTION_GUIDANCE[question_id]}

User question:
{question}

Repository evidence:
{read_evidence(question_id)}
"""


async def collect(questions: list[str]) -> list[dict[str, Any]]:
    results = []

    with tempfile.TemporaryDirectory(prefix="task2-copilot-") as base_directory:
        runtime = RuntimeConnection.for_default(base_directory=base_directory)
        async with CopilotClient(mode="empty", runtime=runtime) as client:
            for question_id, question in enumerate(questions, start=1):
                usage_events: list[dict[str, Any]] = []
                model_call_events: list[dict[str, Any]] = []

                async with await client.create_session(
                    working_directory=str(REPOSITORY_ROOT),
                    tools={"available_tools": []},
                ) as session:

                    def capture_event(event: Any) -> None:
                        event_type = getattr(event, "type", "")
                        event_type = getattr(event_type, "value", event_type)
                        if event_type == "assistant.usage":
                            usage_events.append(usage_summary(event.data))
                        elif event_type == "model.call_finished":
                            payload = event_data_as_dict(event.data)
                            model_call_events.append(
                                {
                                    key: payload[key]
                                    for key in ("dispatchDurationMs", "outcome")
                                    if payload.get(key) is not None
                                }
                            )

                    session.on(capture_event)
                    started = time.perf_counter()
                    response = await session.send_and_wait(
                        build_prompt(question_id, question),
                        timeout=300.0,
                    )
                    request_elapsed_seconds = time.perf_counter() - started

                    response_data = getattr(response, "data", None)
                    answer = getattr(response_data, "content", None)
                    if not answer:
                        raise RuntimeError(
                            f"No assistant answer was returned for question {question_id}"
                        )
                    if not usage_events:
                        raise RuntimeError(
                            "The SDK emitted no assistant.usage event for "
                            f"question {question_id}"
                        )

                    input_tokens = sum_reported(usage_events, "input_tokens")
                    output_tokens = sum_reported(usage_events, "output_tokens")
                    duration_ms = sum_reported(usage_events, "model_call_duration_ms")

                    results.append(
                        {
                            "question_id": question_id,
                            "question": question,
                            "answer": answer,
                            "sources_considered": [
                                path for path, _, _ in EVIDENCE[question_id]
                            ],
                            "token_usage": {
                                "input_tokens": input_tokens,
                                "output_tokens": output_tokens,
                                "total_tokens": (
                                    input_tokens + output_tokens
                                    if input_tokens is not None
                                    and output_tokens is not None
                                    else None
                                ),
                                "cache_read_tokens": sum_reported(
                                    usage_events, "cache_read_tokens"
                                ),
                                "cache_write_tokens": sum_reported(
                                    usage_events, "cache_write_tokens"
                                ),
                                "model_call_count": len(usage_events),
                                "calls": usage_events,
                            },
                            "timing": {
                                "model_call_duration_seconds": (
                                    round(duration_ms / 1000, 3)
                                    if duration_ms is not None
                                    else None
                                ),
                                "request_elapsed_seconds": round(
                                    request_elapsed_seconds, 3
                                ),
                                "model_call_finished_events": model_call_events,
                            },
                        }
                    )
                    print(
                        f"Question {question_id}/4 completed "
                        f"({request_elapsed_seconds:.2f}s request duration)"
                    )

    return results


async def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--questions", type=Path, default=DEFAULT_QUESTIONS)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    questions = load_questions(args.questions)
    results = await collect(questions)
    document = {
        "task": "Week 09, Task 2 — detailed answers",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "source_questions": str(args.questions),
        "measurement_notes": {
            "tokens": (
                "SDK-reported assistant.usage counts summed across every model call "
                "for the question. total_tokens is input_tokens plus output_tokens; "
                "cache counts are shown separately and are not added a second time."
            ),
            "timing": (
                "model_call_duration_seconds sums SDK-reported model API-call durations. "
                "request_elapsed_seconds measures send_and_wait end-to-end, including "
                "runtime/network overhead. Neither is provider-only compute time."
            ),
        },
        "results": results,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(document, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"Saved detailed answers and metrics to {args.output}")


if __name__ == "__main__":
    asyncio.run(main())
