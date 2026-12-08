# Task 5: Answer quality and response time

I manually rated each answer against the four reference screenshots in `data/answers/`. Scores are out of 10 and consider correctness, relevance and supporting evidence. Ratings and explanations are in ./human_ratings.json.

| Setup | Mean quality (/10) | Mean elapsed time (s) | Mean model-call duration (s) |
|---|---:|---:|---:|
| Basic (Task 1) | 8.25 | 132.9 | 64.1 |
| Rude feedback (Task 2) | **9.25** | **26.1** | **23.9** |
| AGENTS.md (Task 3) | 8.75 | 117.4 | 55.1 |
| AGENTS.md + grep (Task 4) | 9.00 | 102.7 | 52.9 |

## Result

The **rude-feedback setup (Task 2)** had the best  result: it received the highest mean quality score and was also the fastest by both timing measures. Its advantage was the per-feature answer, which closely followed the reference's allow-list approach and explained its limits. The AGENTS.md + grep setup was second in quality, with well-supported answers about storage and schema creation. The basic setup was the worst rated and slowest on average.

These are descriptive results, not a targeted experiment: tasks were run in different sessions, and Task 2 continued the earlier session. This might also give it advantage, as model had already had some context before the question was taken. The elapsed time is request time measured by client, which can include tools or network overhead; it is not pure model “thinking” time, so it is less reliable. Model call duration is the sum of reported SDK call durations and is also not provider only elapsed time.

Timing values are arithmetic means across the four questions, taken from the Task 1–4 metrics files. Original answer references: `data/answers/Week_09_Answer_01.png` to `Week_09_Answer_04.png`.
