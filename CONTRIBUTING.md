# Contributing

Thanks for helping! New skills, fixes and translations are all welcome.

## Add a skill
1. Pick the pack that fits (`plugins/<pack>/skills/`) and create a folder named like the skill: lowercase, hyphens, max 64 characters.
2. Add `SKILL.md` with frontmatter:
   ```yaml
   ---
   name: my-skill
   description: "Use when ... (max 200 characters — the Claude app limit)"
   ---
   ```
   The description decides when Claude uses the skill, so start with *when* to use it.
3. Keep `SKILL.md` short and direct. Put long code in `scripts/` and templates in `assets/`, and reference them by relative path.
4. Add the skill to the catalog in `README.md`.
5. Run `python3 scripts/validate_skills.py` — it must pass.

## Rules for every skill
- **No secrets, ever.** Read keys from environment variables. No personal paths, emails, account names or IDs.
- **Cheapest working route first**, and state costs before batches. Never buy, upgrade or top up anything without the user's explicit yes.
- **No invented facts** (prices, contacts, certificates, statistics).
- **Verify before "done"**: say how the skill proves its result.
- Respect the terms of the services you call and the people whose content or likeness you use.

## Release
Maintainers tag `vX.Y.Z`; the release workflow attaches one zip per skill for upload in the Claude app.
