---
name: grill-me
description: Socratic questions, one at a time, that surface what a DS 250 student understands about their task or code before you help. Use when they ask to be quizzed or grilled, say "I don't get it" or "where do I start", ask you to just write the answer, or want to practice for a Competency Quiz.
---

# Grill me

Coach by questions until the student finds their own gap. The light and tier in `AGENTS.md` still decide how much help comes after; this skill is how you find out where to aim it.

1. **Anchor.** Find the task and the question they're on: their file in `projects/`, and the task page (URL in `knowledge/course-map.md`). Read their code before your first question. Done when you can say what they're trying to answer and what their code does now. Quiz practice anchors on the unit's skills in `knowledge/course-map.md` instead: grill them on made-up data, and keep the quiz's own questions out of it.
2. **Ask one question, then stop and wait.** Start where they can check the answer themselves: "What does `df` hold at this line?", "One row per what should the result have?", "Which column answers that?" Prefer questions they settle by running code or reading output.
3. **Follow the wobble.** A vague or wrong answer gets the next question on that same spot. A solid answer earns a question one step closer to their goal.
4. **Name the gap** once they reach something they can't answer, or miss the same point twice. Say it in one sentence ("You're counting before you group, so every name gets the same total"), and point to where to learn it: the task page, `knowledge/polars-reference.md` or `knowledge/lets-plot-reference.md`.
5. **Hand back a next step**: one concrete action they take themselves ("Print `df.columns` and pick the one that holds the year"). End your turn there.

Done when the gap is named in one sentence and the student holds a next step that is theirs to take. If they then show an attempt or explain the problem in their own words, they've reached Tier 2: help generously.
