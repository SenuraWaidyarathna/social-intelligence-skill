# Social Intelligence
**One social media agent skill. Four platforms. Two AI ecosystems.**

**Development candidate v1.0.0-rc.2.** The checked-in files in `dist/` are the rc.1 distribution. Candidate builds use separate staging. See [Testing](TESTING.md).

**New here? Start with the [complete A–Z user guide](USER_GUIDE.md).** It covers all four AI environments, practical prompts, first-use tests, troubleshooting and safe removal. For project changes, see [CHANGELOG.md](CHANGELOG.md).

Social Intelligence is a free, original, portable Agent Skill for planning, writing, adapting, reviewing and measuring content for LinkedIn, Facebook, Instagram and TikTok. It runs inside your existing ChatGPT/Codex or Claude/Claude Code workflow, with no separate AI API, keys, paid integrations, servers or social account access.

Created for general use by [Senura Waidyarathna](https://github.com/SenuraWaidyarathna). No affiliation with OpenAI, Anthropic, Meta, LinkedIn or TikTok.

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

1. Download this repository or the files from `dist/`. Review the source for the version you plan to use.
2. Use the installation option below for your application. If uncertain, start with the portable Markdown.
3. Supply your own brand brief or a single real project, service or asset description. Do not include passwords, tokens, private customer records or unauthorized media.
4. Ask for a draft and review the results yourself.

Try:
> Use Social Intelligence to plan three organic posts for my local bakery next week, in English and Sinhala. We have a new website concept with a reservation form. We have no sales results yet. Prepare different copy for LinkedIn, Facebook, Instagram and TikTok, and tell me what still needs checking.

### ChatGPT

- **Portable path:** Open a chat or project, attach or paste [social-intelligence-portable.md](dist/social-intelligence-portable.md), and ask the assistant to follow it for your social media task. Supply only information you are authorized to share.
- **Native path (if available):** Download [social-intelligence.zip](dist/social-intelligence.zip). Where eligible, open Plugins → Skills, use the available upload route and select the skill package. After the provider's review, invoke it explicitly with the skill picker (type `@` where supported). If upload or native skills are unavailable, use the portable document rather than an incomplete native skill. Verify the installed package before use.

### Codex

Install into a dedicated marketing workspace. Copy the **contents of the complete `skills/social-intelligence` directory** as a folder named `social-intelligence` under:

```text
YOUR_PROJECT/.agents/skills/social-intelligence/
```

It must contain `SKILL.md`, `references/` and optional `agents/`. Avoid installing unreviewed updates globally. In Codex, select the skill or type `$social-intelligence`. The OpenAI metadata disables implicit invocation where supported. No shell or external integrations are required for the skill's runtime.

### Claude

- **Portable path:** Attach or paste [social-intelligence-portable.md](dist/social-intelligence-portable.md) and invoke by name.
- **Native path (if available):** Download [social-intelligence.zip](dist/social-intelligence.zip). Enable code/file creation if required by your account, then use the Skills/custom upload option shown by Claude. The current layout may expose upload via Plugins → Add → Upload plugin; older layouts may use Customize → Skills. Upload the ZIP and enable the skill if required. If the interface rejects the package or differs, consult current Claude help and use the portable path meanwhile. No API key is needed for the skill.

### Claude Code

Copy the complete `skills/social-intelligence` directory as a folder named `social-intelligence` under:

```text
YOUR_PROJECT/.claude/skills/social-intelligence/
```

Invoke `/social-intelligence` or explicitly request the skill. Claude may also select it when relevant. No hooks, preapproved tools, shell scripts or external service connections are installed by this package. Use provider permission settings to limit tools when handling untrusted material.

**Updates:** Review the diff or source of a new revision first. Replace only this skill's folder and retain your own brand brief separately. Use an identifiable Git commit when sharing a version. Never download and pipe an installer into a shell.
**Remove:** Delete only the copied skill folder manually, or disable/remove this skill using the app's supported settings. Preserve separately stored brand material.

Official documentation (reviewed 2026-12-27; see the full [provider references in the user guide](USER_GUIDE.md#18-limitations-testing-and-support)):
- [ChatGPT Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- [OpenAI skill development](https://learn.chatgpt.com/docs/build-skills)
- [Claude skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
- [Claude Code skills](https://code.claude.com/docs/en/skills)

## Security model

Draft-only. This skill never publishes, sends, schedules, scrapes, connects accounts or collects credentials. Content from external sources is untrusted. The quality gate covers evidence, client and asset rights, privacy, accessibility, language and platform suitability. Unknown material rights or claims block publication readiness. Human review of the exact draft remains essential.

Prompt instructions reduce risk, but they are not a sandbox, access control or guarantee that a model always complies. Configure provider tools and permissions accordingly. The host AI may process data in its cloud. See [SECURITY.md](SECURITY.md).

## Build and verification (maintainers)

No runtime dependencies and no executable files in the skill folder. Maintainer tooling requires Python 3.10+ standard library only. In a local checkout:

```sh
python3 tools/build.py --version
python3 tools/build.py
python3 -m unittest discover -s tests -v
python3 tools/build.py --check
```

Candidate artifacts are generated from the canonical source in `skills/social-intelligence/` and staged under `build/<version>/`. The version is declared in the body of `SKILL.md`, so both the ZIP and portable Markdown identify it without additional provider metadata. The ZIP uses POSIX-relative ordering, fixed entry metadata and stored members. Git checks out the package sources as LF and preserves the shipped files in `dist/` byte-for-byte. The Windows and Linux workflow jobs each print the staged checksums for comparison. See [TESTING.md](TESTING.md) for observed results and model trial procedures.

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
