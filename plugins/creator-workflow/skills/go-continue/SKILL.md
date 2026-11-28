---
name: go-continue
description: "Use when the user sends only \"go\", \"continue\", \"давай\" or \"davom et\" with no task: pick up the most recently active project and move it one real step forward."
---

# "Go": continue the active project

When the user sends a one-word nudge, don't ask what to do. Find the work that's in motion and keep it moving.

## Steps
1. Look at what the agent remembers or can see, newest first: memory files / project notes (sorted by last update), recent chats in this project, open task lists, the repo's latest commits or TODO files.
2. Read the 2–3 most recent candidates and each one's own preferences or rules file if it has one.
3. Pick the project updated most recently. On a tie, prefer the one with a clear unfinished next step ("next…", "plan…", "wants…").
4. Work out the **single next concrete step** from the latest notes (e.g. "build the Mini App from the scraped products", "render the next promo video").
5. Check where the work lives:
   - Needs the user's own computer (local files, installed apps): use only the folders and apps the user has already granted. If they aren't available, say in one line that this session isn't linked to their computer, and do the cloud part right here (code, scripts, drafts, designs).
   - Can be done in the cloud or browser: start straight away.
6. Follow the project's own rules (language, preferred tools, budget).
7. Ask everything that needs approval at the very start, in one go. Then work through to the end.
8. Finish with 1–2 lines in the user's language: which project, what was done (with proof), what's next.

## Rules
- Don't ask "which project?". Pick one and say which one you picked.
- Only stop to ask when a step would spend money, publish or send something externally, or delete the user's work.
- Normal safety rules still apply: no passwords or payment details typed by the agent, no CAPTCHAs.
