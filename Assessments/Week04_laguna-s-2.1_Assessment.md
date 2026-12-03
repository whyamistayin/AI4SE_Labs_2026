# Assessment by laguna-s-2.1

## Week 04 Requirements — Task 1
- Awarded: 5b out of 5b
- Commentary: The network is a well-structured LangGraph map-reduce workflow with three LLM-invoking nodes (extraction, normalization, review) powered by three distinct models, two deterministic nodes (ingestion, finalization), and a bounded review-to-normalization feedback loop. Evidence integrity is enforced through deterministic verbatim-source verification and a constrained Pydantic citation schema, so citations cannot be fabricated. The generated document is a single structured Markdown file with unique REQ-NNN IDs, MoSCoW priority scale, traceability to source documents, a discarded-candidates blacklist section, and unresolved review findings surfaced rather than hidden. All ANS and OS requirements are met with supporting tests.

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

- **ANS1** - `requirements_network/workflow.py:24-29` — graph nodes `extract` (`extract_candidates`), `normalize` (`normalize_requirements`), and `review` (`review_requirements`) — three nodes that each call `model.invoke(...)` on a ChatOpenAI LLM client.
- **ANS2** - `requirements_network/ingestion_node.py:97` (`ingest_documents`), deterministic directory discovery, `.eml`/`.txt` parsing with `hashlib` document IDs, and overlap chunking; `requirements_network/finalization_node.py:215` (`finalize_output`) deterministic validation and Markdown rendering — both contain no LLM invocation.
- **ANS3** - `requirements_network/workflow.py:35-39` (`add_conditional_edges("review", _review_route, {"revise": "normalize", ...})`) and `requirements_network/workflow.py:13-20` (`_review_route` returns `"revise"` when findings exist and `revision_round < max_revision_rounds`) — review findings route back to normalization, bounded by `--max-revision-rounds`.
- **ANS4** - `requirements_network/llm.py:22-26` — roles map to three distinct models: `gpt-6-luna` (extract), `gpt-5.4-nano` (normalize), `gpt-5.6-luna` (review); confirmed by `tests/test_llm_config.py:27-42`.
- **ANS5** - `requirements_network/workflow.py:3` (`from langgraph.graph import END, START, StateGraph`), `StateGraph(NetworkState)` (line 24), `add_node`/`add_edge`/`add_conditional_edges` (lines 25-39), `graph.compile()` (line 41); pinned in `requirements.txt:1`.
- **OS1** - `requirements_network/finalization_node.py:94-110` and `:215-219` — `_markdown()` (state plus deterministic nodes, priority scale, requirements with derived-from traceability, discarded candidates, extraction gaps, review status) builds one document and `finalize_output` writes it to a single `output/requirements.md`; the generated file is a single structured document.
- **OS2** - `requirements_network/finalization_node.py:114-117` — each requirement is rendered as `### REQ-{index:03d}: {requirement.name}`, producing unique ordered IDs (REQ-001 .. REQ-059 in the output).
- **OS3** - `requirements_network/finalization_node.py:11-28` (`_unique_requirements` raises `ValueError` if a duplicate survives normalization) and `requirements_network/extraction_node.py:122-129` (chunk-level deduplication by canonical identity); the normalizer merges semantic duplicates.
- **OS4** - `requirements_network/schemas.py:37-41` (`Requirement.sources: list[SourceReference]`), `requirements_network/finalization_node.py:126-134` renders "Derived from:" with `path`, line range, `document_id`, `chunk_id`, `candidate_id`, and verbatim `>` evidence quote for every accepted requirement in the output.
- **OS5** - `requirements_network/schemas.py:12-16` (`CandidateRequirement.name` short name, `description` self-contained paragraph) and `extraction_node.py:25-35` system prompt requiring "Each description must be a useful paragraph" — every output requirement has a short name and a paragraph explanation.
- **OS6** - `requirements_network/schemas.py:8` (`Priority = Literal["Must", "Should", "Could"]`); `requirements_network/finalization_node.py:102-107` writes a "## Priority scale" section explaining Must/Should/Could, and `:119` writes `**Priority:**` per requirement; the output contains both.
- **OS7** - `requirements_network/normalization_node.py:42-46` system prompt instructs merging duplicates, using "consistent terminology", and identifying contradictions; conflicts and nonsensical candidates are routed to the discarded list with reasons (`finalization_node.py:137-161` in output).
- **OS8** - `requirements_network/review_node.py:12-20` system prompt checks "missing source coverage" and "lost requirement evidence"; the review reports coverage gaps and the bounded loop surfaces them; extraction gaps are recorded for manual inspection (`finalization_node.py:163-184`).
- **OS9** - `requirements_network/finalization_node.py:137-161` renders a "## Discarded or conflicting candidates" section with name, paragraph, disposition reason, and sources; the output's discarded section records each rejected candidate (e.g. duplicative shelf-space candidates, mis-cited evidence candidates) with explicit rationale.
