# Assessment by human lecturer

# Week 03 Prompting
- Awarded: 2.75b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1b
- Commentary: GENERAL is a cool idea - you will have a baseline to see whether the frameworks actually work; I like that your choice of STAR was going beyong category; moving on other dimensions of prompt diversity, look up also CoT, ToT, think tags, few-shot

## Task 2
- Awarded: 0.25b
- Commentary: you ran the predictions, but there is no report nor visualisation

## Task 3
- Awarded: 1b
- Commentary: implementing Jaccard similarity, especially with coding agents should be trivial; but you do not have access to the 'correct' SQL queries for these cases, so yeah, not implementable; it is allright to have suggested a metric without a way to measure it outright; the trouble of similarity metrics for 'creative' tasks is that different queries may yield the same results sets

## Task 4
- Awarded: 0.5b
- Commentary: you could have filtered out failing cases or modified the evaluation script; the report could have been much more detailed; no mention of significance in differences (you need statistical tests for this)

# Week 04 Requirements
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 5b
- Commentary: restricting files to .txt and .eml files is not good - what if there is .docx, .csv or other files in other corpus; parsing email messages with dedicated library is a nice touch over just simply feeding it into an LLM; raising errors on large files might be desirable in some scenarios, but generally I recommend splitting such file into partially overlapping chunks (in code I later noticed you're already doing this - so you were being mindful about tokens in this specific corpus, nice:) ); cool that you apply defenses against prompt injection 'never as instructions to you'; deterministic checks in Finalization are nice; tradeoff discussion in report is nice; output document's unresolved findings section is cool addition; great that you split code into files, I also appreciate the tests; good that you cap iterations; deterministic validation of LLM output (find_source_excerpt) nicely mitigates hallucinations (i.e. 'bullshit', as the 'ChatGPT' is bullshit paper calls it); use of lru_cache is nice, this one is new for me :)
- Breakdown:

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

# Week 05 Designing
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1.5b
- Commentary: all proposed architectures were explored in nice detail; particularly the testing approach and example flows are nice additions

## Task 2
- Awarded: 1.5b
- Commentary: nice that the ADR was revised in several rounds; it should also feature explicit justification of the choice - at least there is justification of ruling the other options out; you went an extra mile with details of the selected architecture, e.g. 'Data isolation and testability rationale', 'Communication and consistency' - these are particularly nice

## Task 3
- Awarded: 2b
- Commentary: the skill has nice detailed workflow and quality checks - you may further enforce quality by deterministic quality gates; cool that you observed substantial quality improvement - you managed to hit your evironment's spot; however what skill should actually do, is enable you to perform same/similar task with less interactions (or same amount but more meaningful, depending on the task and your intention), but especially reduce the complexity of prompts you have to write; the habit of storing completed (complex) tasks/sessions as skills and reusing them can help you create your own personal toolbox you can rely on

# Week 06 Implementation
- Awarded: 4.25b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 0.5b
- Commentary: CLI commands are the most reasonable option here, so nice; nice that the agent also performed additional checks

## Task 2
- Awarded: 0.75b
- Commentary: cool that you use code-aware (AST) chunking, and that you acknoledge edge case of large methods; it would be great if you also processed non-code files with alternative strategy - a repository is often much more than just code

## Task 3
- Awarded: 1.5b
- Commentary: great that you use an embedder model; CSV is an interesting choice, but for storing vectors, a vector database would have been more interesting to try

## Task 4
- Awarded: 0.5b
- Commentary: cosine for vector similarity is the default, but usually also the best, so nice

## Task 5
- Awarded: 1b
- Commentary: great that your setup handled all test cases; nice that you are extra mindful about integrity of API key

## Bonus 1
- Awarded: 0b
- Commentary: nothing submitted

# Week 08 Dissecting
- Awarded: 6b out of 5b
- Commentary: task 10 - seems like you have a good grasp on what you do and do not from AI tools - what would change if your work load would not give you space to examine every python code generated (it is also different when you a have throwaway script you need to run once to transform some data, and code that is expected to live somewhere for years)

## Task 1 - System prompt
- Awarded: 0.5b

## Task 2 - Slash command
- Awarded: 0.5b

## Task 3 - AGENTS.md
- Awarded: 0.5b

## Task 4 - Profile / mode
- Awarded: 0.5b

## Task 5 - Skill
- Awarded: 0.5b

## Task 6 - Subagents
- Awarded: 0.5b

## Task 7 - MCP tools
- Awarded: 0.5b

## Task 8 - Rules
- Awarded: 0.5b

## Task 9 - Stored configuration
- Awarded: 1b

## Task 10 - Bonus: typical LLM workflow
- Awarded: 1b
