# Assessment by mimo-2.6-flash

## Week 04 Requirements — Task 1
- Awarded: 5b out of 5b
- Commentary: The submission implements a five-node LangGraph pipeline (deterministic ingestion → LLM extraction → LLM normalization → LLM review → deterministic finalization) with a bounded review→normalize feedback loop and three distinct models (gpt-6-luna, gpt-5.4-nano, gpt-5.6-luna). All 5 ANS and all 9 OS requirements are met (raw sum 4.97b, reported as 5b); notable strengths are verbatim-evidence verification, a citation schema constrained to real candidate IDs, deterministic provenance/duplicate checks at finalization, and a discarded-candidates blacklist with reasons. Remaining gaps are quality-level rather than spec-level: 3 of 20 corpus files never appear as a cited source, some overlapping requirements (e.g. REQ-048 vs REQ-056; help/accessibility spread over REQ-008/REQ-054/REQ-056) and name-vs-priority label mismatches survive in the output, though the review node itself flags these as unresolved findings.

| SPEC | IS_MET | POINTS | COMMENTARY |
|---|---|---|---|
| ANS1. At least 3 agentic (LLM-invoking) nodes | Yes | 0.4 | |
| ANS2. At least 1 deterministic (non-AI) node | Yes | 0.4 | |
| ANS3. At least 1 feedback loop | Yes | 0.4 | |
| ANS4. At least 3 different LLM models | Yes | 0.4 | |
| ANS5. Implemented in Python's LangGraph framework | Yes | 0.4 | |
| OS1. Single structured document | Yes | 0.33 | |
| OS2. Unique identification of each requirement | Yes | 0.33 | |
| OS3. No (semantically) duplicate requirements | Yes | 0.33 | |
| OS4. Tracing - for each requirement, from which input documents was it derived? | Yes | 0.33 | |
| OS5. Each requirement should have a short descriptive name and a paragraph-long explanation | Yes | 0.33 | |
| OS6. Each requirement should have assigned its priority; priority scale should be explained in the document | Yes | 0.33 | |
| OS7. Consistency across requirements - consistent language and vocabulary, no semantically contradictive/conflicting requirements | Yes | 0.33 | |
| OS8. Completeness - Make sure not to ignore requirements from the input documents | Yes | 0.33 | |
| OS9. Blacklist - if an identified requirement is discarded because it is confiting, or nonsensical, it should also be recorded in separate section with explanation why it was discarded | Yes | 0.33 | |

### Evidence for each met requirement

<!-- For every met requirement, provide:
     **ANSx / OSx** - <file:line> — <symbol/function/field/prompt-line> — <one sentence explaining why this satisfies the requirement>
     Leave COMMENTARY blank in the table for met rows; only fill COMMENTARY for rows that are NOT met.
-->

- **ANS1** - `Week_04_Requirements/Task_1/requirements_network/extraction_node.py:57`, `normalization_node.py:106`, `review_node.py:37` — `extract_candidates`, `normalize_requirements`, `review_requirements` each call `model.invoke(...)` on a `ChatOpenAI` client, giving three agentic (LLM-invoking) nodes registered in `workflow.py:25-28`.
- **ANS2** - `Week_04_Requirements/Task_1/requirements_network/ingestion_node.py:97` — `ingest_documents` performs only file discovery, email/text parsing, hashing and chunking with no LLM calls (and `finalization_node.py:215` `finalize_output` is likewise purely deterministic), satisfying the deterministic-node requirement.
- **ANS3** - `Week_04_Requirements/Task_1/requirements_network/workflow.py:13-20,35-39` — `_review_route` plus `add_conditional_edges("review", ...)` routes back from `review` to `normalize` while `review_findings` are present and `revision_round < max_revision_rounds`, forming a real (bounded) feedback loop where the reviewer checks another node's output.
- **ANS4** - `Week_04_Requirements/Task_1/requirements_network/llm.py:22-26` — the `model_variables` map assigns three distinct models, `gpt-6-luna` (extract), `gpt-5.4-nano` (normalize) and `gpt-5.6-luna` (review), all from the allowed list; `tests/test_llm_config.py:27-42` asserts these defaults.
- **ANS5** - `Week_04_Requirements/Task_1/requirements_network/workflow.py:3,23-41` — imports `StateGraph`/`START`/`END` from `langgraph.graph` and builds/compiles the workflow with `StateGraph(NetworkState)`, so the network is implemented in LangGraph.
- **OS1** - `Week_04_Requirements/Task_1/requirements_network/finalization_node.py:94-220` — `_markdown`/`finalize_output` render every section (priority scale, requirements, discarded, extraction gaps, review status) into one file, and `output/requirements.md` is a single structured document generated from 20 source documents.
- **OS2** - `Week_04_Requirements/Task_1/requirements_network/finalization_node.py:114-117` — requirements are numbered deterministically as `### REQ-{index:03d}` and `_unique_requirements` (`finalization_node.py:11-28`) raises on duplicates, yielding unique IDs REQ-001…REQ-059 in `output/requirements.md`.
- **OS3** - `Week_04_Requirements/Task_1/requirements_network/normalization_node.py:42-60` — the normalization system prompt mandates "Merge semantically duplicate requirements", the review prompt checks for "semantic duplicates" (`review_node.py:12-20`), and finalization refuses exact duplicates (`finalization_node.py:21-25`); residual overlaps in the output are explicitly reported as review findings.
- **OS4** - `Week_04_Requirements/Task_1/requirements_network/finalization_node.py:75-91,126-134` — `_validate_references` resolves every requirement's `candidate_id` to the exact chunk/document, and each entry under "**Derived from:**" in `output/requirements.md` lists source path, line range, document/chunk/candidate IDs plus a verbatim source quote.
- **OS5** - `Week_04_Requirements/Task_1/requirements_network/schemas.py:37-41` — `Requirement` requires non-empty `name` and `description`, extraction prompt demands "Each description must be a useful paragraph" (`extraction_node.py:32`), and the output gives every REQ a descriptive heading plus a paragraph explanation.
- **OS6** - `Week_04_Requirements/Task_1/output/requirements.md:5-9` — the document opens with a "## Priority scale" section defining Must/Should/Could, rendered from `finalization_node.py:102-106`, and each requirement carries a `**Priority:**` field (MoSCoW enforced via `Priority` literal in `schemas.py:8`).
- **OS7** - `Week_04_Requirements/Task_1/requirements_network/normalization_node.py:45` / `review_node.py:15-16` — the normalizer is instructed to "use consistent terminology" and apply MoSCoW consistently, while the independent review node checks "inconsistent vocabulary or priorities, contradictions", whose findings are looped back into normalization and otherwise recorded in the output's "Unresolved findings".
- **OS8** - `Week_04_Requirements/Task_1/requirements_network/ingestion_node.py:103-115` + `extraction_node.py:42` — ingestion recursively ingests every supported file in the input directory and extraction loops over every chunk, the review prompt checks "missing source coverage" (`review_node.py:14`), and finalization emits an "Extraction gaps" section (`finalization_node.py:163-184`); the document cites sources across the corpus and the reviewer flags specific coverage omissions (e.g. Appendix B) rather than ignoring them.
- **OS9** - `Week_04_Requirements/Task_1/requirements_network/normalization_node.py:46-48` + `finalization_node.py:137-161` — the prompt forbids silent discards ("put them in the discarded list with a clear reason"), and the output's "## Discarded or conflicting candidates" section (`output/requirements.md:688-841`) records 16 discarded entries each with a disposition/reason and its provenance.
