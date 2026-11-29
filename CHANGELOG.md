# Changelog

Notable changes in each release. Full notes: [Releases](https://github.com/surenganne/switchboard/releases).

## Unreleased

- Docs: the README says `/switchboard:gaps` pairs well with [find-skills](https://github.com/vercel-labs/skills/tree/main/skills/find-skills), which Switchboard never runs itself
- Docs: a Troubleshooting section in the README for a missing or old `python3`, updates that aren't picked up, and turning off `primary` mode ([#31](https://github.com/surenganne/switchboard/issues/31))

## [0.10.1](https://github.com/surenganne/switchboard/releases/tag/v0.10.1) - 2026-11-28

- Fixes from the review of `/switchboard:gaps` ([#42](https://github.com/surenganne/switchboard/pull/42)): `route` judges a gap on the best candidate's score, not the first one's; a failed gap-log write no longer fails `route`; `gaps.jsonl` no longer stores `stack`; appends to `choices.jsonl`, `usage.jsonl` and `gaps.jsonl` never follow a symlink (also where `O_NOFOLLOW` is missing) and reset an existing log to 0600; `forget` descriptions name all the history it deletes; docs say where direct-choice gaps live; the no-network test covers more standard-library network modules

## [0.10.0](https://github.com/surenganne/switchboard/releases/tag/v0.10.0) - 2026-11-28

- `/switchboard:review`: one short list combining audit, hygiene and gaps (at most 3 items per section, one action each), with an optional weekly session-start reminder (`{"review_reminder": false}` turns it off); `audit` groups now include `passed_over`, the top picks that were passed over ([#43](https://github.com/surenganne/switchboard/issues/43))

## [0.9.0](https://github.com/surenganne/switchboard/releases/tag/v0.9.0) - 2026-11-28

- `/switchboard:gaps`: task types no installed skill covers, with a search phrase you can run yourself; `route` marks them `gap: true` ([#41](https://github.com/surenganne/switchboard/issues/41))

## [0.8.3](https://github.com/surenganne/switchboard/releases/tag/v0.8.3) - 2026-11-28

- Re-profile a skill when its bundled scripts change, not only its `.md` files ([#37](https://github.com/surenganne/switchboard/pull/37))

## [0.8.2](https://github.com/surenganne/switchboard/releases/tag/v0.8.2) - 2026-11-28

- `/switchboard:status` lists the overlapping entries in each task area ([#39](https://github.com/surenganne/switchboard/pull/39))

## [0.8.1](https://github.com/surenganne/switchboard/releases/tag/v0.8.1) - 2026-11-23

- Docs: the primary gate stays quiet for 10 minutes after a recorded choice ([#21](https://github.com/surenganne/switchboard/pull/21))

## [0.8.0](https://github.com/surenganne/switchboard/releases/tag/v0.8.0) - 2026-11-23

- Opt-in primary routing mode (`enforce` setting) ([#20](https://github.com/surenganne/switchboard/pull/20))
- Docs: make the repo easier to find and contribute to ([#19](https://github.com/surenganne/switchboard/pull/19))

## [0.7.0](https://github.com/surenganne/switchboard/releases/tag/v0.7.0) - 2026-11-18

- Profile Claude Code's native skills; better category and focus coverage ([#18](https://github.com/surenganne/switchboard/pull/18))

## [0.6.1](https://github.com/surenganne/switchboard/releases/tag/v0.6.1) - 2026-11-17

- Fixes from code review of agent routing and compact results ([#16](https://github.com/surenganne/switchboard/pull/16))

## [0.6.0](https://github.com/surenganne/switchboard/releases/tag/v0.6.0) - 2026-11-17

- Route and track agents, usage analytics, compact MCP results ([#15](https://github.com/surenganne/switchboard/pull/15))

## [0.5.4](https://github.com/surenganne/switchboard/releases/tag/v0.5.4) - 2026-11-17

- Hooks skip content hashing during scans so prompts never time out ([#14](https://github.com/surenganne/switchboard/pull/14))

## [0.5.3](https://github.com/surenganne/switchboard/releases/tag/v0.5.3) - 2026-11-17

- Hooks keep reminding to route until a choice is recorded ([#13](https://github.com/surenganne/switchboard/pull/13))

## [0.5.2](https://github.com/surenganne/switchboard/releases/tag/v0.5.2) - 2026-11-17

- Past picks break score ties; broader prompt reminders ([#12](https://github.com/surenganne/switchboard/pull/12))

## [0.5.1](https://github.com/surenganne/switchboard/releases/tag/v0.5.1) - 2026-11-17

- Offer real choices between overlapping skills ([#11](https://github.com/surenganne/switchboard/pull/11))

## [0.5.0](https://github.com/surenganne/switchboard/releases/tag/v0.5.0) - 2026-11-17

- Animated stickers in the activity report ([#10](https://github.com/surenganne/switchboard/pull/10))

## [0.4.0](https://github.com/surenganne/switchboard/releases/tag/v0.4.0) - 2026-11-17

- Skill hygiene: usage log and `/switchboard:hygiene` ([#9](https://github.com/surenganne/switchboard/pull/9))

## [0.3.0](https://github.com/surenganne/switchboard/releases/tag/v0.3.0) - 2026-11-17

- Role field for ranking (performs / assists / meta) ([#8](https://github.com/surenganne/switchboard/pull/8))
- CI runs tests in `python:<version>-slim` containers ([#7](https://github.com/surenganne/switchboard/pull/7))

## [0.2.1](https://github.com/surenganne/switchboard/releases/tag/v0.2.1) - 2026-11-17

- `/switchboard:report` activity report, profiled-skills table, README visuals ([#4](https://github.com/surenganne/switchboard/pull/4))
- `record_choice` rejects unknown ids; route ranks by task coverage ([#5](https://github.com/surenganne/switchboard/pull/5))
- Never block skills the user named; CI; hardening ([#6](https://github.com/surenganne/switchboard/pull/6))

## [0.2.0](https://github.com/surenganne/switchboard/releases/tag/v0.2.0) - 2026-11-17

- `/switchboard:report` local HTML activity report ([#3](https://github.com/surenganne/switchboard/pull/3))
- Docs: GitHub install command, repo links, spec status ([#2](https://github.com/surenganne/switchboard/pull/2))

## [0.1.0](https://github.com/surenganne/switchboard/releases/tag/v0.1.0) - 2026-11-17

- First release ([#1](https://github.com/surenganne/switchboard/pull/1))
