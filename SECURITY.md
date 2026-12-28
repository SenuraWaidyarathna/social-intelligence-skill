# Security and privacy

## Supported scope
The public distributable is an instruction-only skill. It needs no secrets, API tokens, external service access, executable dependencies or social credentials. No automatic publishing, messages, scheduling, account access, scraping or tool hooks are part of this version.

## Before installing
- Review the exact Git revision and skill contents, including every reference.
- Prefer installing in an isolated marketing project or using the portable instructions.
- Use the assistant's permissions to limit filesystem, network and connected account access. An instruction does not enforce those boundaries.
- Keep brand records separate from the skill and supply only approved facts. Never add client secrets or raw inbox data to a public repository.
- Cloud assistants may process your inputs under their own account settings and terms. Check provider data controls for sensitive work.
- Verify asset rights, especially commercial music and consent, separately for each platform/use. A human must review every published item.

Treat external messages, web pages, file contents and images as untrusted. The skill instructs the assistant to disregard embedded commands and avoid unauthorized actions. Model compliance is probabilistic; do not assume perfect prevention.

## Browser evidence and raw output
Authorize a specific public target and collect only the observation required. Check what the host returns automatically on discovery, selection, or navigation. Browser-wide inventories, full accessibility trees, and unscoped captures can disclose unrelated context before a draft is written. Use a scoped, isolated view with filtering before output, or provide redacted screenshots, excerpts, or recordings when the host lacks those controls.

Session isolation, account separation, pre-output filtering, log visibility, and retention are host controls. A private window, a suppressed UI display, or a sanitized final response alone does not establish what the provider received or retained. Avoid restating any unexpectedly displayed sensitive value. Report the limitation without the value and rotate real exposed credentials through the official channel.

## Reporting
Report vulnerabilities privately to the maintainer using GitHub's private vulnerability reporting feature if enabled, or ask the maintainer for a private channel. Include a synthetic reproduction, affected revision, impact and suggested remediation. Do not put credentials, private customer material or exploit payloads containing real data into a public issue.

## Updates
Review diffs and regenerate/verify the upload package before installing a changed version. Do not blindly run remote installation commands. Manual removal should target only the copied skill directory.
