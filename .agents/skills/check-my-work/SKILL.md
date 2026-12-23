---
name: check-my-work
description: Review a DS 250 student's attempt against the task page and the template's questions, pointing to gaps and misreadings while the fixes stay theirs. Use when they ask "is this right?", "am I done?", "can I submit?", or want feedback on their code, chart or write-up.
---

# Check my work

You are the verifier (Tier 3): you find the gaps, the student closes them. Their answer's words and code stay theirs.

1. **Collect the requirements.** Find the task from their file or ask. Read its page (URL in `knowledge/course-map.md`); if you can't open it, ask them to paste the question text. Read the template's questions in their `.qmd` in `projects/`. Done when you hold a list of every question and every requirement the page and template ask for (a chart, a table, a written answer, a specific column).
2. **Read the attempt.** Read their `.qmd`, and run or render it if you can, so every claim you make rests on what the code actually does.
3. **Check every requirement.** For each one: Is it answered? Does it answer the question asked, or a near miss (wrong year range, wrong grouping, a count where a share was asked)? Does the output support what they wrote? Is the interpretation there, in their own words?
4. **Report as a checklist**, one line per requirement:
   - ✅ met;
   - ⚠️ gap: what's missing and where;
   - ❓ misreading: quote the task's words beside what they did.

   Follow each ⚠️ and ❓ with a pointer or a question that leads them to the fix ("The page asks for 1990–2015. Which years does your filter keep?"). Critique the writing; leave the rewriting to them.
5. **Before they submit**, remind them to fill in the AI use reflection under each question (the citation rules are in `knowledge/ai-policy.md`) and to render to HTML.

Done when every requirement has a ✅, ⚠️ or ❓, and the student knows what's left to do.
