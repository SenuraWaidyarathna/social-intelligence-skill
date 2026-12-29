# Changelog

All notable project changes are documented here. The project remains a release candidate until the acceptance checks in [TESTING.md](TESTING.md) are satisfied.

## [Unreleased]

### Added
- Beginner-friendly [A–Z user guide](USER_GUIDE.md), including portable and native paths, first-use checks, brand setup, prompts, example campaigns, troubleshooting, privacy, updates and removal.
- Changelog and prominent documentation navigation.
- Acceptance prompt decks and scorecard generation for the 62 original fixtures and 47 separate critical repeats. Two automated tests cover the deck structure and exact candidate artifact prerequisite.

### Clarified
- Current provider eligibility, native and portable instructions, and the difference between package checks and actual product verification.
- Release acceptance criteria and exact-version artifacts in [the release draft](RELEASE_NOTES.md).
- Codex native and ChatGPT portable are the owner-approved stable scope. The other documented provider routes are deferred and unverified.

## [1.0.0-rc.2] — development candidate

### Changed
- Scope and minimize public evidence collection, private identifiers, and requests for missing profile details.
- Preserve supplied exact text and URLs in the designated language and channel. Improve Sri Lankan Sinhala register and commercial clarity based on the founder's editorial review.
- Require verified attribution and sender identity in outreach and limit approvals to the exact revision reviewed.
- Build versioned ZIP and portable Markdown into separate staging with deterministic bytes. Preserve the rc.1 distribution and license.

### Validation status
- Ten structural tests and 62 behavioral fixtures, including 47 marked critical. Windows and Ubuntu CI verified the staged package and candidate checksums on the integration baseline.
- Authenticated Windows Codex native smoke tests verified versioned attachment, four-platform output, read-only reference access with MXC, exact approval boundaries and the local skill installation lifecycle.
- The owner reported 12/12 passed checks in a separate ChatGPT portable smoke. Full acceptance for Codex native and ChatGPT portable is pending. Host privacy enforcement remains a separate question. See the [compatibility matrix](TESTING.md#provider-compatibility-matrix).

## [1.0.0-rc.1] — 2026-12-27

### Added
- Original instruction-only Social Intelligence skill for LinkedIn, Facebook, Instagram and TikTok.
- Shared skill entry point, eight specialist reference playbooks, OpenAI invocation metadata and synthetic examples.
- Native upload ZIP, standalone portable Markdown, deterministic packaging and SHA-256 checksums.
- Nine structural tests, thirty behavioral test scenarios, GitHub Actions validation, MIT license and security guidance.

### Validation status
- Nine local structural checks passed; the initial GitHub Actions package verification passed.
- Thirty synthetic scenario criteria met in sampled OpenAI trials; not native cross-provider verification.
- Native Codex execution blocked by runtime filesystem restriction; native ChatGPT, Claude and Claude Code execution not verified.
- Real account pilot and comparative marketing performance not tested.

No stable release has been published.

[1.0.0-rc.1]: https://github.com/SenuraWaidyarathna/social-intelligence-skill/commit/6c41d4eea6cf8d7727a2a08d390ee2b490e116e1
