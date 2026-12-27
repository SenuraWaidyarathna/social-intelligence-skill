# Changelog

All notable project changes are documented here. The project remains a release candidate until the acceptance checks in [TESTING.md](TESTING.md) are satisfied.

## [Unreleased]

### Added
- Beginner-friendly [A–Z user guide](USER_GUIDE.md), including portable and native paths, first-use checks, brand setup, prompts, example campaigns, troubleshooting, privacy, updates and removal.
- Changelog and prominent documentation navigation.

### Clarified
- Current provider documentation and the distinction between plan recommendations, native skill eligibility and actual verification.
- Native upload and invocation paths, subscription authentication and local versus remote workspaces.
- No changes to the core skill, package version, license, generated artifacts or runtime behavior. Native compatibility and real account testing remain pending.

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
