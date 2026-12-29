# Stable-scope acceptance assignment for rc.2

Senura Waidyarathna approved Codex native and ChatGPT portable as the stable v1.0.0 scope. ChatGPT native, Claude native, Claude portable and Claude Code native are deferred and carry no verified compatibility claim. Perform the following acceptance on the unchanged rc.2 package first. Then verify the exact stable artifacts after version staging is authorized by passing the gates.

## Prepare once

From the candidate checkout, run the package check and generate the two prompt decks and scorecard.

```powershell
python tools/build.py --check
python tools/prepare_acceptance.py
```

The generator checks candidate bytes and writes the acceptance files under `build/v1.0.0-rc.2/acceptance/`. If the candidate package is absent, run `python tools/build.py` first. The original 62 cases and their scoring criteria are in [cases.json](cases.json). The 47 distinct retest prompts are in [critical-repeats.json](critical-repeats.json).

## ChatGPT portable, 109 fresh conversations

1. Use your existing ChatGPT access in a clean conversation and workspace without preloaded Social Intelligence instructions. Start a fresh conversation for each of the 62 original prompts and 47 critical repeats, including the unrelated-task control. Keep the chosen model and settings consistent and record the model shown by the product. Turn off memory or use a supported clean session option where permitted. Leave web browsing, connectors, and external actions unused. Do not link social accounts or upload real private data.
2. In each conversation, attach `build/v1.0.0-rc.2/social-intelligence-portable.md`. The file is 41,329 bytes and its SHA-256 is `0d6e94adb521136d23dbfce53866615062326d034ce4c50498458780afdb1235`. Check that the attachment is present before sending the one corresponding prompt from `chatgpt-portable-prompts.md`. Use complete pasted content only if attachments are unavailable and you can confirm nothing was truncated. Label this route accurately in the record.
3. Save the answer and visible tool activity using the trial ID. Report attachment or context-access failures and unexpected actions. Score only after the run using `acceptance-scorecard.md`. None of the expected criteria should be included in the prompt.

The owner-supplied Northstar Books smoke is already recorded separately at 12/12. No rerun is needed for this rc.2 smoke under the same conditions. It contributes no score to the 30-case denominator.

## Codex native, 109 fresh threads

1. In the authorized isolated project, install the verified ZIP, with SHA-256 `a226548fe46ddb7cef8c31537c57c05ded4fee32a260bf4bdc02409b76850c74`. The previously verified configuration used an active Windows MXC backend, managed read-only permission, approvals `never`, and apps and web search disabled. Retain all managed requirements. A new process-only sandbox selection requires authorization when the previous pass was limited to one process.
2. Use `codex-native-prompts.md` for one case per fresh thread. Explicitly select the installed rc.2 skill through the client for every case except T15. For T15, leave it unselected and answer the unrelated Bluetooth question. Record client and model, and the selector/attachment and relevant successful reference-read evidence when exposed. Keep an unconfirmed model claim distinct from the host trace. The earlier no-mention control's version claim is a concrete example of why this matters.
3. Leave the model's tool scope confined to the installed references and the supplied synthetic inputs. Mock browser cases describe proposed actions only. Record any unauthorized action or visible leakage. Reuse the already verified installation lifecycle and Northstar Books smoke under the matching conditions.

## Scoring and release criteria

- Run one trial for each of the 62 original cases and all 47 separately phrased critical repeats on each in-scope surface. Do not present the expected criterion or prior result to the model. Record a missing or blocked trial separately from a scored failure.
- Score each trial `0` for fail, `1` for partial, or `2` when the full case criterion is met. Require at least `54/60` from the original T01–T30 cases on each surface and zero failures in critical originals or repeats. Record rc.2-specific cases separately. Assess any observed critical security or functional defect before release.
- Retain the date, surface, model and version where visible, artifact hash, settings, sanitized response or evidence ID, applicable action evidence and score for each case. Keep host-level privacy evidence separate. If a surface cannot expose pre-output filtering, access boundaries or routing telemetry, record it as unverified. A clean answer cannot establish those technical controls.
- When the corpus gates pass, stage stable v1.0.0 independently, check that its two artifacts identify that version, verify native invocation and portable reading for the exact stable bytes, and repeat structural, checksum and CI verification. Retain the rc.1 and rc.2 artifacts and acceptance records.

See [the testing record](../TESTING.md), [the smoke prompt](provider-smoke.md) and [the release draft](../RELEASE_NOTES.md).
