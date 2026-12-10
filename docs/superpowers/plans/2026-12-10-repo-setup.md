# Repo Setup Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans. Steps use checkbox (`- [ ]`) syntax.

**Goal:** Reorganise the docs by phase and create a local git history dated on the real days.
**Architecture:** Move files, fix links, then build commits in order with `GIT_AUTHOR_DATE`/`GIT_COMMITTER_DATE` (+05:30).
**Tech Stack:** git, bash.
**Spec:** `docs/superpowers/specs/2026-12-10-repo-setup-design.md`

## Global Constraints
- Local only; no remote, no push.
- Commit dates exactly as in the spec's commit order, timezone +05:30.
- Each commit message notes the files are their current version and ends with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.

## Review Focus
- Relative links between docs still resolve after the move (check: no `](` target missing).
- `git log` dates match the spec order and are monotonic.
- No file left untracked at the end (`git status` clean).
- `.gitignore` does not hide any project file (`git status --ignored` shows none of the 46).
- `validate_config.py` still runs from its new location with 0 errors.

---

### Task 1: Move files and fix links
- [ ] Move per spec mapping; remove empty `project-documents/`.
- [ ] Find relative links (`](…)`, backtick paths to other docs) and update them.
- [ ] Verify: link-check script reports 0 missing; `python -I client-inputs/validate_config.py` reports 0 errors.

### Task 2: README and .gitignore
- [ ] README: name, description, status, folder map, reading order, AI/human boundary, "no real claim data".
- [ ] .gitignore per spec.

### Task 3: Dated commits
- [ ] `git init -b main`; commits 1–15 in spec order with the given dates (commit 10 `--allow-empty`).
- [ ] Verify: `git log --format='%ad %s'` matches the order; `git status` clean.
