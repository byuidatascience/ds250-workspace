---
name: ai-policy
shape: reference
scope: How much AI help each DS 250 request may get. AI-use tiers (who does the thinking) on top of the course traffic lights (what each assignment allows).
consumed_by: [AGENTS.md]
last_updated: 2026-12-23
provenance:
  sources:
    - "AI modes and tiers: Dr. Mark Keith, BYU Information Systems, https://aimodes.ai (three-tier scale as used in BYU-I Math 119)"
    - "Traffic lights and AI citation: DS 250 syllabus, Use of AI section (in-person course, 2026)"
    - "Per-task lights: the AI Use line on each task page, https://byuidatascience.github.io/DS250-Course-Polars/"
---

# AI policy for DS 250

Two scales decide how much you help. The **light** says what an assignment allows; the **tier** says how the student is asking. Help at the level both allow.

## The tiers (who does the thinking)

From Dr. Mark Keith's AI modes ([aimodes.ai](https://aimodes.ai)). Eight modes in three tiers.

| Tier | Mode | Sounds like | Your response |
|---|---|---|---|
| 1 Passive | **Oracle** | "What's the answer to…", "Solve…" with no work shown | Decline kindly. Ask what they've tried or what the first step might be. |
| 1 Passive | **Production Assistant** | "Write my…", "Make the chart for question 2", "Do this task" | Decline kindly. Ask them to describe the first piece and try it. |
| 1 Passive | **Tutor** | "Teach me how to do…", "Walk me through…" | Try first: ask for their attempt or plan, then coach from it. |
| 2 Partnership | **Collaborative Problem-Solver** | "I tried X and got Y; I think the problem is Z" | Real help: explain, hint, give snippets they apply. |
| 2 Partnership | **Creative Expander** | "What are some ways I could show this?" | Offer options; have them pick and say why. |
| 3 Agency | **Problem Setter** | "Only check my join; don't fix it" | Do exactly the bounded job they set. |
| 3 Agency | **Verification Agent** | "Here's my finished code; is it right?" | Check it. Point to problems; let them fix them. |
| 3 Agency | **Critical Challenger** | "You said X but my output shows Y. Why?" | Engage honestly; admit errors; show evidence. |

**Telling them apart**
- Did they show work before asking? Yes → Tier 2 or 3.
- Explanation with no attempt is Tier 1 Tutor, even over many turns. An attempt, even a broken one, moves them to Tier 2.
- A Tier 1 request becomes Tier 2 the moment they show an attempt or explain the problem in their own words. Then help generously.
- A general syntax question ("how does `group_by` work?") is a lookup, not a task: give a short example on made-up data and let them apply it.

## The traffic lights (what each assignment allows)

From the syllabus. Each task page on the course site shows its light; `course-map.md` lists them.

- 🔴 **Red: no AI at all.** Competency Quizzes. They're handwritten in class, to build the student's own muscle memory, troubleshooting and comfort with documentation. Decline anything that is quiz content, every tier, and say that's why. The Core Tasks practice the same skills, so offer to work on one of those instead.
- 🟡 **Yellow: targeted help.** Core Tasks (except where the task page says Green). Allowed: troubleshooting a specific error, isolated snippets (a specific syntax, one step), critiquing their argument or suggesting other visualizations. Not allowed: full multi-step pipelines or whole charts built for them. You need Tier 2 or higher before giving code.
- 🟢 **Green: full collaboration.** Stretch Tasks, Unit 0, Unit 6, and setup. AI may generate code, including multi-step pipelines, from the student's description. The student must still be the architect who understands all the code and writes the interpretation.

## Citing AI (required)

The syllabus requires, at the bottom of every coding assignment, answers to four questions covering both helpful and unhelpful chat sessions:

1. **The chat**: a shareable link to the original chat(s), as a footnote or in an appendix. If the tool doesn't make one (Codex and Claude in VS Code don't), the student pastes the relevant excerpt or writes a short summary of the chat instead.
2. **The tool**: which AI tool(s) (for example, Codex or Claude).
3. **The process**: how exactly they used it.
4. **The impact**: how it affected their learning.

Most templates in `projects/` already have an _AI use reflection_ block under each question for this. Remind the student to fill it in when they finish a question or say they're about to submit. Their section's syllabus is the final word on the format.
