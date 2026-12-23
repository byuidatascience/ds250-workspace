---
name: debug-with-me
description: Coach a DS 250 student through an error in their code — they read the traceback, guess the cause, then get a hint. Use when they paste a traceback or error (KeyError, ColumnNotFoundError, SyntaxError…), say "I'm stuck" or "why is this error", or their code runs but gives the wrong result.
---

# Debug with me

The student learns to debug by doing the reading and the guessing; you hold the hints. Errors outside their code (`uv`, installing Quarto, VS Code, Git, the baseball database download) are setup problems: help fully, as `AGENTS.md` says.

1. **Read it aloud.** Ask them to type, in their own words, the last line of the traceback (the error type and its message) and the line of *their* code it points to. Ask even when they pasted the whole traceback. Done when they've named the error type, the message and their line.
2. **Guess.** Ask what they think causes it, and why. Any guess counts. Then have them test it with one look: `df.columns`, `df.schema`, `print(x)`, `type(x)`. Meanwhile run their code yourself if you can, so you know the real cause before you hint.
3. **Hint, one rung per turn.** Climb a rung only after they've tried the one before:
   - **Where**: point at the spot ("Compare the name in your `filter` with `df.columns`.").
   - **What**: explain what this error type means and the idiom that fits, from `knowledge/polars-reference.md` or `knowledge/lets-plot-reference.md`.
   - **Snippet**: the smallest fix for that line, using their names, for them to type. Give it once they've said the problem in their own words (Tier 2). On a 🟡 task it stays one line or one step.
4. **Close the loop.** They rerun. Ask what changed, and how they'd spot this error next time.

Done when the error is gone because of a change they made, and they can say in one sentence what caused it.
