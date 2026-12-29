# Social Intelligence v1.0.0 release draft

**Release decision: pending acceptance.** The current package is `v1.0.0-rc.2`. The proposed v1.0.0 highlights below describe candidate changes for review. A stable package will need the final version and its own validation once the release gates are met.

Social Intelligence is Senura Waidyarathna's personal MIT-licensed project for drafting and reviewing social content for LinkedIn, Facebook, Instagram and TikTok. It supports planning, creative adaptation, analytics, privacy-aware engagement and manual handoff in the chosen host assistant. It needs no separate API, server or social account connection.

## Changes since rc.1

- More precise privacy scoping for profile evidence, imported messages and tool results.
- Sinhala copy with improved register and commercial clarity, while retaining exact approved names, Unicode and URLs in the requested fields.
- Fact-based outreach with verified attribution and sender identity, plus review tied to the exact revision.
- Reproducible versioned ZIP and portable Markdown builds, with the rc.1 package preserved.

## Validation and release gates

The integrated rc.2 package passed the automated structural checks and Windows and Ubuntu CI. Native Windows Codex passed the isolated smoke test with an active read-only MXC sandbox. The founder accepted the sampled Sinhala copy with normal human editing. See [testing results and their limits](TESTING.md).

- Verify ChatGPT portable execution in an independent ChatGPT session. Run native ChatGPT, Claude and Claude Code tests using existing eligible access or obtain an explicit owner decision on the release scope.
- Complete the required behavioral acceptance on each target surface in scope, including fresh-context and critical-case repeats. Record host-level privacy limitations and any untested control separately.
- After acceptance, stage the stable version and repeat version, build, checksum, package and CI validation against that exact revision. Retain the original rc.1 and rc.2 evidence.
- Obtain final owner approval before merging or publishing a stable release.

The skill supplies instructions and reduces risk through review and data minimization. The host controls access, isolation and retention. Exact drafts still require human approval and manual publication.
