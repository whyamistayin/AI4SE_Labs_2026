#!/usr/bin/env python3
"""Re-run questions.csv through the Copilot SDK and save reported usage and timing.

Requires Python 3.11+ and microsoft-copilot-sdk:
    python -m pip install microsoft-copilot-sdk
Run from any directory:
    python collect_metrics.py
"""

from __future__ import annotations

import argparse
import asyncio
import csv
import json
import time
from pathlib import Path
from typing import Any

from copilot import CopilotClient


TASK_DIR = Path(__file__).resolve().parent
WEEK_DIR = TASK_DIR.parent.parent
DEFAULT_QUESTIONS = WEEK_DIR / "data" / "questions.csv"
DEFAULT_OUTPUT = WEEK_DIR / "data" / "task_1_sdk_metrics.json"


def load_questions(path: Path) -> list[str]:
    with path.open(encoding="utf-8-sig", newline="") as source:
        rows = list(csv.reader(source))

    if not rows or not rows[0] or not rows[0][0].strip().lower().startswith("question"):
        raise ValueError(f"Expected a Question header in {path}")

    questions = [row[0].strip() for row in rows[1:] if row and row[0].strip()]
    if not questions:
        raise ValueError(f"No questions found in {path}")
    return questions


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


def reported_number(payload: dict[str, Any], *keys: str) -> int | float | None:
    for key in keys:
        value = payload.get(key)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return value
    return None


def sum_reported(events: list[dict[str, Any]], *keys: str) -> int | float | None:
    values = [reported_number(event, *keys) for event in events]
    if not values or any(value is None for value in values):
        return None
    return sum(value for value in values if value is not None)


async def collect(questions: list[str], repository_root: Path) -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []

    async with CopilotClient(mode="coding-agent") as client:
        for question_id, question in enumerate(questions, start=1):
            usage_events: list[dict[str, Any]] = []
            model_call_events: list[dict[str, Any]] = []

            async with await client.create_session(
                working_directory=str(repository_root)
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
                    "Answer this question using the repository as evidence. "
                    "Do not modify any files.\n\n" + question,
                    timeout=300.0,
                )
                elapsed_seconds = time.perf_counter() - started

                response_data = getattr(response, "data", None)
                answer = getattr(response_data, "content", None)
                if not answer:
                    raise RuntimeError(f"No assistant answer was returned for question {question_id}")

                input_tokens = sum_reported(
                    usage_events, "input_tokens"
                )
                output_tokens = sum_reported(
                    usage_events, "output_tokens"
                )
                model_call_duration_ms = sum_reported(
                    usage_events, "model_call_duration_ms"
                )

                results.append(
                    {
                        "question_id": question_id,
                        "question": question,
                        "answer": answer,
                        "token_usage": {
                            "input_tokens": input_tokens,
                            "output_tokens": output_tokens,
                            "total_tokens": (
                                input_tokens + output_tokens
                                if input_tokens is not None and output_tokens is not None
                                else None
                            ),
                            "cache_read_tokens": sum_reported(
                                usage_events, "cache_read_tokens"
                            ),
                            "cache_write_tokens": sum_reported(
                                usage_events, "cache_write_tokens"
                            ),
                            "model_call_count": len(usage_events),
                            "usage_events": usage_events,
                        },
                        "timing": {
                            "request_elapsed_seconds": round(elapsed_seconds, 3),
                            "model_call_duration_seconds": (
                                round(model_call_duration_ms / 1000, 3)
                                if model_call_duration_ms is not None
                                else None
                            ),
                            "definition": (
                                "request_elapsed_seconds is client-measured and includes "
                                "runtime, network, and tools. model_call_duration_seconds "
                                "sums the SDK-reported assistant.usage duration values; "
                                "these are model API-call durations, not provider-only "
                                "compute time. Raw model.call_finished events are retained."
                            ),
                            "model_call_finished_events": model_call_events,
                        },
                    }
                )
                print(
                    f"Question {question_id}/{len(questions)} recorded "
                    f"({elapsed_seconds:.2f}s request duration)"
                )

    return results


async def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--questions", type=Path, default=DEFAULT_QUESTIONS)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    questions = load_questions(args.questions)
    results = await collect(questions, WEEK_DIR.parent)
    document = {
        "source_questions": str(args.questions),
        "measurement_notes": {
            "tokens": (
                "Taken from Copilot SDK assistant.usage events. Null means the runtime "
                "did not report that field. Counts include root-agent and sub-agent "
                "model calls; cached tokens are reported separately and are not added "
                "again. total_tokens is input_tokens plus output_tokens."
            ),
            "timing": (
                "request_elapsed_seconds is client-measured end-to-end request duration. "
                "model_call_duration_seconds sums SDK-reported API-call duration; neither "
                "should be interpreted as provider-only compute time."
            ),
        },
        "results": results,
    }

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(document, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"Saved metrics for {len(results)} questions to {args.output}")


if __name__ == "__main__":
    asyncio.run(main())
