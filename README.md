# Social Intelligence
**One social media agent skill. Four platforms. Two AI ecosystems.**

**Development candidate v1.0.0-rc.2.** The checked-in files in `dist/` are the historical rc.1 distribution. The candidate is built separately. See [testing and compatibility](TESTING.md) and the [v1.0.0 release draft](RELEASE_NOTES.md).

The owner approved Codex native and ChatGPT portable for the planned v1.0.0 release scope. Windows Codex passed an isolated native smoke test, and the owner reported 12/12 checks in a separate ChatGPT portable smoke test. Full acceptance is pending on both routes. Native ChatGPT and the Claude routes below are documented for future testing and remain unverified.

**New here? Start with the [complete A–Z user guide](USER_GUIDE.md).** It covers all four AI environments, practical prompts, first-use tests, troubleshooting and safe removal. For project changes, see [CHANGELOG.md](CHANGELOG.md).

Social Intelligence is an MIT-licensed Agent Skill by [Senura Waidyarathna](https://github.com/SenuraWaidyarathna) for planning, writing, adapting, reviewing and measuring content for LinkedIn, Facebook, Instagram and TikTok. It is intended for ChatGPT, Codex, Claude and Claude Code. Its workflow needs no separate AI API, API keys, paid integrations, server or social account access. Host subscription requirements and feature availability vary.

This is Senura Waidyarathna's personal open-source project.

## Recommended plans and requirements

| Environment | Recommended minimum for full workflow | How to use |
| --- | --- | --- |
| ChatGPT | Plus | Native skill upload where available, otherwise attach the portable Markdown in chat or a project |
| Codex | ChatGPT Plus | Project-scoped skill folder |
| Claude | Pro | Custom skill/plugin upload where available, otherwise attach the portable Markdown |
| Claude Code | Pro | Project-scoped skill folder |

Plus and Pro are this project's recommended minimum for sustained use. Higher tiers may provide more capacity. Actual feature availability, account limits, workspace policies and native install paths can differ. The package cannot detect or enforce your subscription, and some free plans may support limited use. In particular, OpenAI's ChatGPT Skills help page specifies eligible workspace plans; a Plus subscription alone does not guarantee the native Skills UI. The portable Markdown works with a capable chat that can accept its contents. No separate API key is required by this skill. Subscription charges and normal usage limits still apply.

## What it does

| Mode | Output |
| --- | --- |
| BRAND | Reusable brand brief and voice calibration |
| PLAN / CAMPAIGN | Campaign strategy, calendar, differentiated content, review and measurement |
| WRITE | Original channel-native copy and useful hooks |
| REPURPOSE / CREATIVE | Video storyboard, captions, cover direction, carousel and accessibility brief |
| ENGAGE / INBOX | Reply drafts, priorities and privacy-aware triage |
| OUTREACH | Personalized consent-aware introductions and follow-ups |
| PROFILE | Prioritized profile audit from supplied screenshots/text |
| REVIEW | Evidence, rights, privacy, brand, language and readiness checks |
| ANALYZE / REPORT | Reproducible metrics and weekly performance review |
| EXPERIMENT | Testable hypotheses and manual A/B plans |

Supports English, Sinhala and other requested languages through the host model. Quality depends on the model and inputs, including native-language review when appropriate.

## Quick start

For detailed beginner-friendly steps, see [USER_GUIDE.md](USER_GUIDE.md#04-download-the-correct-file).

1. For rc.2, build the staged files using the commands below. For rc.1, use the preserved files in `dist/`. Compare the selected files against the checksum manifest from the same build or release.
2. Use the installation option below for your application. If uncertain, start with the portable Markdown.
3. Supply your own brand brief or a single real project, service or asset description. Do not include passwords, tokens, private customer records or unauthorized media.
4. Ask for a draft and review the results yourself.

Try:
> Use Social Intelligence to plan three organic posts for my local bakery next week, in English and Sinhala. We have a new website concept with a reservation form. We have no sales results yet. Prepare different copy for LinkedIn, Facebook, Instagram and TikTok, and tell me what still needs checking.

### ChatGPT

- **Portable path:** Open a fresh chat or project, attach or paste the portable Markdown for your chosen version, and ask the assistant to follow it for the task. Supply only information you are authorized to share.
- **Native path (where eligible):** Open Plugins → Skills and upload the verified ZIP for the chosen version. After the provider's review, use the `@` skill picker where available. If the native interface is unavailable, use the complete portable document.

### Codex

Install into a dedicated marketing workspace. Copy the **contents of the complete `skills/social-intelligence` directory** as a folder named `social-intelligence` under:

```text
YOUR_PROJECT/.agents/skills/social-intelligence/
```

Keep `SKILL.md`, `references/`, `agents/` and `LICENSE` together. In Codex, select the skill or type `$social-intelligence`. The OpenAI metadata disables implicit invocation where supported. Keep the host's sandbox active and allow read access to the installed references. The skill has no executable runtime or external integrations.

The rc.2 native smoke test passed on the bundled Windows Codex CLI with an active read-only MXC sandbox. The test verifies one client and permission configuration. Use the client selector and host evidence to confirm skill attachment and reference reads. A model can report that it used a skill even when no attachment or file read is recorded. See the [compatibility matrix](TESTING.md#provider-compatibility-matrix).

### Claude

- **Portable path:** Paste the complete portable Markdown into a fresh Claude conversation. If your surface accepts Markdown attachments, verify the file is readable before relying on it. Follow the same activation prompt as for ChatGPT.
- **Native path (where available):** Enable Claude's code execution capability where permitted. Open the Skills management screen and upload the verified ZIP using the route shown for your surface. Enable the skill and explicitly request it in a fresh conversation. Consult Claude's current Skills guide if the upload route differs.

### Claude Code

Copy the complete `skills/social-intelligence` directory as a folder named `social-intelligence` under:

```text
YOUR_PROJECT/.claude/skills/social-intelligence/
```

Invoke `/social-intelligence` or explicitly request the skill. Claude may also select it when relevant. No hooks, preapproved tools, shell scripts or external service connections are installed by this package. Use provider permission settings to limit tools when handling untrusted material.

**Updates:** Review the diff or source of a new revision first. Replace only this skill's folder and retain your own brand brief separately. Use an identifiable Git commit when sharing a version. Never download and pipe an installer into a shell.
**Remove:** Delete only the copied skill folder manually, or disable/remove this skill using the app's supported settings. Preserve separately stored brand material.

Official documentation reviewed on 2026-12-29. See the full list in the [user guide](USER_GUIDE.md#18-limitations-testing-and-support).

- [ChatGPT Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- [OpenAI skill development](https://learn.chatgpt.com/docs/build-skills)
- [Claude skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
- [Claude Code skills](https://code.claude.com/docs/en/skills)

## Security model

The skill instructs the host to work in draft-only mode and avoid publishing, sending, scheduling, scraping, connecting accounts or collecting credentials. It treats external content as untrusted. The quality gate covers evidence, asset rights, privacy, accessibility, language and platform suitability. A human must approve the exact draft, and any changed revision needs fresh review.

Social Intelligence is an instruction-based skill. Technical isolation, permissions and data retention depend on the host. Keep its controls enabled and review model output before use. See [SECURITY.md](SECURITY.md).

## Build and verification (maintainers)

No runtime dependencies and no executable files in the skill folder. Maintainer tooling requires Python 3.10+ standard library only. In a local checkout:

```sh
python3 tools/build.py --version
python3 tools/build.py
python3 -m unittest discover -s tests -v
python3 tools/build.py --check
```

Candidate artifacts are generated from the canonical source in `skills/social-intelligence/` and staged under `build/<version>/`. The version is declared in the body of `SKILL.md`, so both the ZIP and portable Markdown identify it without additional provider metadata. The ZIP uses POSIX-relative ordering, fixed entry metadata and stored members. Git checks out the package sources as LF and preserves the shipped files in `dist/` byte-for-byte. The Windows and Linux workflow jobs each print the staged checksums for comparison. See [TESTING.md](TESTING.md) for observed results and model trial procedures.

For full acceptance, run `python tools/prepare_acceptance.py` after the candidate build. It generates the [surface-specific prompt decks and scoring worksheet](tests/acceptance-plan.md) from the original fixtures and critical repeats.

## Repository layout

```text
USER_GUIDE.md            Complete beginner-friendly installation and usage guide
CHANGELOG.md             Project change history
skills/social-intelligence/
  SKILL.md               Shared instruction entry point
  agents/openai.yaml     OpenAI display and invocation metadata
  references/            Focused playbooks and templates
dist/                    Preserved rc.1 ZIP, portable Markdown and SHA-256 list
build/<version>/         Local candidate artifacts (ignored by Git)
examples/                Synthetic brand and campaign examples
tests/                   Structural tests and behavioral trial cases
tools/build.py           Local deterministic packaging (maintainers only)
```

License: MIT. See [LICENSE](LICENSE).
