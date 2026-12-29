# Social Intelligence v1.0.0 release draft

**Release decision is pending acceptance.** The current package is `v1.0.0-rc.2`. The owner approved Codex native and ChatGPT portable as the planned v1.0.0 scope. ChatGPT native, Claude native, Claude portable and Claude Code native are deferred and unverified. A stable package will need the final version and its own verification once the release gates are met.

Social Intelligence is Senura Waidyarathna's personal MIT-licensed project for drafting and reviewing social content for LinkedIn, Facebook, Instagram and TikTok. It supports planning, creative adaptation, analytics, privacy-aware engagement and manual handoff in the chosen host assistant. It needs no separate API, server or social account connection.

## Changes since rc.1

- More precise privacy scoping for profile evidence, imported messages and tool results.
- Sinhala copy with improved register and commercial clarity, while retaining exact approved names, Unicode and URLs in the requested fields.
- Fact-based outreach with verified attribution and sender identity, plus review tied to the exact revision.
- Reproducible versioned ZIP and portable Markdown builds, with the rc.1 package preserved.

## Validation and release gates

The integrated rc.2 package passed the automated structural checks and Windows and Ubuntu CI. Native Windows Codex passed an isolated smoke test with an active read-only MXC sandbox. The founder reported 12/12 passed checks from a separate ChatGPT portable smoke and accepted the sampled Sinhala copy with normal human editing. See [testing results and their limits](TESTING.md).

- Complete the [full behavioral acceptance](tests/acceptance-plan.md) for native Codex and portable ChatGPT. Each route needs 62 originals and 47 critical repeats, a score of at least 54/60 on the 30-case baseline, and zero critical failures. Record host privacy controls and any missing telemetry separately.
- After acceptance, stage the stable version and verify native invocation and portable reading with the exact v1.0.0 artifacts. Repeat the structural, checksum, reproducible build and CI checks. Retain the original rc.1 and rc.2 evidence.
- Obtain final owner approval before merging or publishing a stable release.

The skill supplies instructions and reduces risk through review and data minimization. The host controls access, isolation and retention. Exact drafts still require human approval and manual publication.
