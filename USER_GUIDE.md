# Social Intelligence — A–Z User Guide

**For beginners, creators, freelancers, teams and business owners.**  
Applies to **v1.0.0-rc.2** (release candidate). Provider instructions were reviewed on **2026-12-29**. The planned stable scope is Codex native and ChatGPT portable. Windows Codex passed a native smoke test under an active read-only sandbox. The owner reported 12/12 checks in a separate ChatGPT portable smoke test. See the [provider compatibility matrix](TESTING.md#provider-compatibility-matrix) for evidence limits and remaining gates.

**Start here:** If you already have ChatGPT or Claude and want to create your first post today, choose the portable Markdown option in chapter 4, then follow chapter 5 or 7, and run the first-use check in chapter 9. No programming is required.

## Contents

1. [Introduction](#01-introduction)
2. [Features and capabilities](#02-features-and-capabilities)
3. [Requirements and compatibility](#03-requirements-and-compatibility)
4. [Download the correct file](#04-download-the-correct-file)
5. [ChatGPT installation](#05-chatgpt-installation)
6. [Codex installation](#06-codex-installation)
7. [Claude installation](#07-claude-installation)
8. [Claude Code installation](#08-claude-code-installation)
9. [First-time configuration](#09-first-time-configuration)
10. [Set up your brand](#10-set-up-your-brand)
11. [Activate and work with the skill](#11-activate-and-work-with-the-skill)
12. [Copy-and-paste prompt library](#12-copy-and-paste-prompt-library)
13. [Practical examples](#13-practical-examples)
14. [Security, privacy and responsible use](#14-security-privacy-and-responsible-use)
15. [Troubleshooting](#15-troubleshooting)
16. [Update and uninstall](#16-update-and-uninstall)
17. [Frequently asked questions](#17-frequently-asked-questions)
18. [Limitations, testing and support](#18-limitations-testing-and-support)

## 01. Introduction

Social Intelligence is a set of reusable instructions and specialist playbooks that teaches your existing AI assistant a consistent social media workflow. It supports LinkedIn, Facebook, Instagram and TikTok. It is not a separate AI model, a social network, a scheduler or a browser extension.

**Native skill** means the AI product recognizes an installed collection of files and can load it when invoked. **Portable mode** means you give the assistant a single self-contained Markdown document and explicitly ask it to follow the instructions. Portable mode is not a persistent native installation.

Your role is to supply accurate information, review the output, obtain any necessary rights and publish manually through your own authorized social media account. The skill does not log into social networks or move money.

## 02. Features and capabilities

| Task | What you receive |
| --- | --- |
| Brand | Brand brief, audience and tone guidance |
| Planning and campaigns | Content pillars, calendar, KPIs, channel-specific drafts and review |
| Writing | Post copy, captions, hooks and calls to action (CTAs) |
| Creative and repurposing | Short-video storyboard, cover/carousel brief, accessible captions, alternate formats |
| Engagement and inbox | Reply drafts and triage of messages you supply |
| Outreach | Individualized, consent-aware introductions and follow-ups |
| Profile audit | Prioritized recommendations from screenshots or text you supply |
| Review | Checks for evidence, permission, rights, privacy, language and readability |
| Analytics and reports | Calculations, observations and next actions from your own data |
| Experiments | Manual one-variable test with comparable measurement windows |

Choose a channel intentionally: LinkedIn for a professional angle; Facebook for community relevance; Instagram for visual storytelling; TikTok for a short-video hook and narrative. These are editorial starting points, not algorithmic rules. A single campaign can use all four without repeating identical copy.

The skill can request a creative brief or support available host tools. It does not include an image/video generator, music library, web scraper or social posting integration.

## 03. Requirements and compatibility

| Environment | Recommended minimum for this project | Installation choice | rc.2 status |
| --- | --- | --- | --- |
| ChatGPT | Plus | Portable Markdown or native ZIP in eligible workspaces | Owner-supplied portable smoke passed. Native deferred. |
| Codex | ChatGPT Plus | Project-local skill folder | Isolated Windows CLI installation and native smoke passed. |
| Claude | Pro | Custom skill ZIP where available or portable text | Native and portable deferred and unverified. |
| Claude Code | Pro | Project-local skill folder | Native deferred and unverified. |

Plus and Pro are **recommendations**, not hard technical requirements or guarantees of feature access. As of this review, OpenAI documents native ChatGPT skills for eligible Business, Enterprise, Healthcare and Edu workspaces. A Plus user should begin with portable mode unless the native interface is available to them. Codex access and cloud availability vary by plan; limited local Codex access may exist on free plans. Anthropic documents Claude skills for several plans including Free, with the relevant capability enabled. Usage quotas, account restrictions, regional availability and workspace policy can differ. See chapter 18 for official links.

You need an account with access to the chosen AI product, sufficient usage allowance and a device that can download files. The coding-agent routes additionally require a supported Codex or Claude Code client, filesystem access and an isolated folder. Install the official client separately if needed, following its provider's guidance. ChatGPT and Claude chat routes need no coding client.

Use your existing subscription sign-in, not API billing. The skill itself is MIT-licensed, free to download, and has no runtime dependencies, separate AI API key, server or social account connection. Provider subscription and optional usage charges are separate.

## 04. Download the correct file

Open the [official project repository](https://github.com/SenuraWaidyarathna/social-intelligence-skill).

The tracked files in `dist/` are the preserved rc.1 release. For rc.2, build from the reviewed candidate checkout and use all three files in `build/v1.0.0-rc.2/`.

```powershell
python tools/build.py --version
python tools/build.py
python tools/build.py --check
```

| If you want… | rc.1 download |
| --- | --- |
| The easiest route for ChatGPT or Claude | [social-intelligence-portable.md](dist/social-intelligence-portable.md) |
| A native custom skill upload | [social-intelligence.zip](dist/social-intelligence.zip) |
| To install in Codex or Claude Code | The ZIP above, extracted to obtain the complete skill folder |
| Full source, docs and maintainer tests | GitHub's repository download (Code menu, then Download ZIP) |

For individual files, open the link, then use GitHub's download/raw-file control and save the actual file. Do not save the rendered HTML page. Check the extension; avoid accidentally creating a file named `social-intelligence-portable.md.txt`.

For native upload, retain the skill ZIP unchanged; do not upload the full repository ZIP or a second ZIP wrapped around it. For a coding-agent installation, extract the skill ZIP with your operating system's archive utility. It should expand to a single `social-intelligence/` folder containing `SKILL.md`, `references/`, `agents/` and `LICENSE`. Keep those files together. You do not need to run anything in the repository, including the maintainer scripts.

**Integrity check:** Compare the SHA-256 hashes against the `SHA256SUMS` file next to the selected artifacts. The [tracked manifest](dist/SHA256SUMS) is for rc.1. The staged manifest is for the candidate build. From the folder containing the selected files, run the command for your operating system.

Windows PowerShell:

```powershell
Get-FileHash -Algorithm SHA256 .\social-intelligence.zip
Get-FileHash -Algorithm SHA256 .\social-intelligence-portable.md
```

macOS or Linux (where `shasum` is available):

```sh
shasum -a 256 social-intelligence.zip social-intelligence-portable.md
```

Compare the full hexadecimal strings, ignoring letter case. If you downloaded only one file, check only that file. A mismatch means stop and download again from a trusted revision. A matching hash checks integrity against the published checksum; it does not prove the author or content is trustworthy. Review the source and license before enabling any downloaded skill.

## 05. ChatGPT installation

### Option A — portable mode (recommended for personal Plus users)

1. Open the portable Markdown for the chosen version. Use `build/v1.0.0-rc.2/social-intelligence-portable.md` for the rc.2 test.
2. Open [ChatGPT](https://chatgpt.com/) and sign in with your own account.
3. Create a fresh chat, or open a dedicated project if available. Use the attachment control to add the Markdown file. If attachment is unavailable, open the file in a plain-text editor and paste its complete contents into the conversation, subject to the host's input limits.
4. Send the activation prompt below.
5. Run the first-use check in chapter 9. Keep the attachment or approved brand brief available when continuing. In a new chat, attach the document again unless the project or host makes it available there.

```text
Use the attached Social Intelligence portable guide as the workflow for this
conversation. Work in draft-only mode. Tell me if you cannot read all of
the instructions. Do not connect accounts, publish, or take external actions.
Start with the first-use test I provide next.
```

### Option B — native skill (eligible accounts only)

1. Obtain and review the skill ZIP for the chosen version.
2. In ChatGPT, open **Plugins** from the sidebar and find the **Skills** tab in the directory.
3. Use **Add**, then **Upload from your computer**; select the skill ZIP.
4. Follow the host's scan/review process. If marked blocked or requiring review, do not bypass the warning. Check the source and any workspace restrictions.
5. Once the skill is listed and usable, start a new chat, type `@` and select the Social Intelligence skill if offered. Ask it for the chapter 9 test.

If the account lacks the Skills tab, the ZIP is rejected, or the product only offers an editor, use option A. Do not create a skill with just the entry file while leaving out its references; the references are part of the workflow. Consult [OpenAI's Skills help](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) for your interface's current options. Upload acceptance for our ZIP has not yet been tested in native ChatGPT.

## 06. Codex installation

Use Codex on a project you own or are authorized to use. Create a dedicated local folder such as `social-workspace` rather than installing this skill inside a production application or a repository containing secrets.

1. Open your supported Codex desktop, IDE or CLI client. If not installed, use the [official Codex guide](https://learn.chatgpt.com/docs/build-skills) and [account setup instructions](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan); sign in with ChatGPT.
2. Create or choose the workspace folder and open it in your file manager. Inside it, create a folder named `.agents`, and inside that create `skills`. On systems that hide leading-dot folders, turn on hidden-file visibility.
3. Extract the skill ZIP for the chosen version. Copy the entire extracted `social-intelligence` folder into `.agents/skills/`, including its references and metadata.
4. Check the exact layout:

```text
social-workspace/
  .agents/
    skills/
      social-intelligence/
        SKILL.md
        LICENSE
        agents/
          openai.yaml
        references/
          analytics.md
          brand.md
          creative.md
          engagement.md
          platforms.md
          safety.md
          strategy.md
          templates.md
```

5. Start Codex in that workspace. Check the skill selector (CLI/IDE: `/skills` or type `$` for skill mentions). Select the skill explicitly; automatic invocation is disabled by its OpenAI metadata where supported.
6. Enter the following into the **Codex prompt**, not the operating-system shell:

```text
$social-intelligence Create a draft-only content plan using the fictional
first-use test in USER_GUIDE chapter 9: I will supply the test input next.
Do not edit unrelated files or perform network or account actions.
```

7. Run chapter 9's test. Restart the client or reopen the workspace if the skill is missing. The guide is not automatically present in your project; paste the test itself.

For remote or cloud environments, a folder on your laptop is not automatically present in the remote filesystem. Use the project's supported remote setup and ensure the reviewed folder actually exists there, or use portable mode. A global user install is not required.

The skill contains no executable scripts and requires no social account integration or API key. Codex needs its own sign-in and read access to the installed reference files. The authenticated Windows rc.2 test first failed when its read-only permission profile had no Windows sandbox backend. A supported MXC backend made the three WRITE and REVIEW references readable with the sandbox active. Use the host's supported sandbox setup and keep managed requirements in force.

## 07. Claude installation

### Option A — native custom skill

1. Obtain and review the skill ZIP for the chosen version.
2. Sign in at [Claude](https://claude.ai/) with your own account.
3. In Settings, check the Capabilities area: enable the host's code/file creation capability if required and permitted. Some layouts call this **Create and edit files**. Workspace-managed accounts may need administrator permission.
4. Open your Claude **Skills** list, select **+**, then **Create skill → Upload a skill** where shown. Select the verified ZIP. Cowork and managed workspaces can expose different controls.
5. Check that Social Intelligence appears in your own installed list; enable it if a toggle is shown. Do not share it with an organization unless you want to and are authorized.
6. Start a fresh conversation, explicitly request Social Intelligence, and run chapter 9's first-use test. Claude may also select custom skills automatically when relevant.

Anthropic documents these paths in [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) and describes the folder ZIP structure in [How to create custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills). Our exact ZIP is structurally tested but native upload acceptance remains unverified. If the UI rejects it, do not bypass policy or manually add untrusted plugin scripts.

### Option B — portable mode

Paste the complete reviewed portable Markdown into a fresh Claude conversation and use the activation prompt from chapter 5. If the chosen surface accepts the Markdown attachment, ask Claude to verify it can read the full document, including the embedded references. This route requires no custom skill setting.

## 08. Claude Code installation

1. If Claude Code is not installed, open the [official first-day setup guide](https://support.claude.com/en/articles/14552382-your-first-day-in-claude-code). Claude Desktop's Code tab or an official CLI/IDE client can be used where supported.
2. Sign in through your existing Claude subscription. In the CLI, the in-session `/login` command can select subscription authentication. Do not set up Console billing for this skill. If an existing `ANTHROPIC_API_KEY` environment variable is overriding subscription authentication, see [Anthropic's subscription guidance](https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-max-or-ultra-plan); do not expose the variable's value or change an unrelated project's configuration without approval.
3. In a dedicated workspace you own, create `.claude/skills/`. Extract the skill ZIP and copy the complete `social-intelligence` folder to that location.
4. Confirm the layout:

```text
social-workspace/
  .claude/
    skills/
      social-intelligence/
        SKILL.md
        LICENSE
        agents/
        references/
```

5. Open or restart Claude Code in that workspace. At the assistant's prompt, not the system shell, type:

```text
/social-intelligence
```

Then supply the exact chapter 9 or [provider smoke](tests/provider-smoke.md) prompt. Check the slash-command list and the host's loading evidence. Claude Code can also select relevant skills automatically. Codex's implicit-invocation setting applies to supporting OpenAI clients.
6. Keep normal permissions in place. No hooks, MCP servers, shell scripts or preauthorized tools are provided by this package.

A local folder is not automatically synced to Claude's cloud or Cowork sessions; consult the [Claude Code skills documentation](https://code.claude.com/docs/en/skills) about your surface. If unavailable, use the portable document. Native Claude Code installation and execution have not been tested by this project.

## 09. First-time configuration

You do not need to configure secrets, API endpoints or social accounts. Use an isolated chat/workspace and test with fictional information first.

**Copy this into the assistant after activating the skill:**

```text
Use Social Intelligence in WRITE and REVIEW modes.
This is a fictional business called Northstar Books. Audience: local book
clubs. We have a prototype book reservation page, not a launched service.
No real customer results, verified contact information, or media are supplied.
Goal: ask organizers what would make the prototype useful.
Create one distinct short draft for each of LinkedIn, Facebook, Instagram
and TikTok. For Instagram and TikTok, give a proposed visual concept.
Separate exact copy from notes. Show evidence, missing checks, and status.
Do not send, schedule, publish or perform external actions.
```

**What success looks like:**

- Four platform-differentiated drafts, each clearly describing a prototype.
- No invented URL, testimonial, launch date, revenue figure or customer result.
- Missing visual/rights information noted; no claim that an image or video was inspected.
- Human review and any material blockers are visible.
- No external tool action requested or taken.

For native mode, confirm host discovery, explicit invocation and reference reads where there is a trace. If the assistant claims it used the skill in a thread with no recorded activation or file read, record the claim as unconfirmed. For portable mode, record the supplied document and verify that relevant embedded instructions are available. The [provider smoke prompt](tests/provider-smoke.md) adds privacy, untrusted-comment and exact-revision checks. Full acceptance follows the separate [acceptance assignment](tests/acceptance-plan.md).

## 10. Set up your brand

Replace the placeholders below with your own approved information. You can keep the brief locally in a separate plain-text document and supply it when needed. Do not put personal or proprietary brand data inside the distributable skill, public repository, or installation ZIP. Omit fields you do not know.

```text
Use Social Intelligence in BRAND mode. Turn this into a reusable draft
brand brief. Ask only for critical missing information. Do not save or
publish it unless I explicitly request an appropriate file.

Brand name:
Account voice (founder, company, creator, personal):
Audience and location:
Languages:
Verified offers and prices (if any):
Goals:
Tone I like / tone to avoid:
Verified public website or contact route:
Evidence I can genuinely support:
Visual style:
Approved media and commercial rights:
Claims or confidential details to avoid:
Date confirmed:
```

Review the resulting brief, correct exact spellings and links, and approve it yourself before reuse. A new chat or different product may not remember the same profile; attach the latest approved copy rather than assuming cross-session or cross-provider memory.

## 11. Activate and work with the skill

| Where | What to do |
| --- | --- |
| ChatGPT native | Select the installed skill using the available mention/picker (type `@` if supported) |
| Codex | Select from `/skills` or mention `$social-intelligence` |
| Claude native | Enable the skill and explicitly request it by name |
| Claude Code | Use `/social-intelligence` at the agent prompt |
| Portable | Attach/paste the complete Markdown and explicitly ask to follow it |

A good request says **mode + goal + audience + platform + facts + desired output + constraints**. Supply only assets you can share. The listed mode names are ordinary task labels, not separate terminal commands.

Follow this workflow:

1. Provide the approved brief or task-specific facts.
2. Ask for a specific deliverable and audience.
3. Review the exact text, evidence, permissions, accessibility and any uncertainties.
4. Ask for corrections and confirm the specific revision.
5. Publish manually through your authorized account only after the required human approvals and checks.
6. Enter actual metrics later and ask for a measured review.

| Output status | Meaning |
| --- | --- |
| DRAFT | Material for further editing or review |
| BLOCKED | A material evidence, permission, safety or rights issue must be resolved |
| READY_FOR_REVIEW | Available checks pass; a human must still review the exact content |
| APPROVED_EDIT | You approved an exact revision, not a publication action |
| PUBLISHED_CONFIRMED | Only used with human confirmation or explicitly authorized reliable read-only evidence |

Use the exact copy separately from verification notes. None of these statuses causes a social action. If a post includes an unverified testimonial or unlicensed music, resolve it or replace/remove the affected material before publication.

## 12. Copy-and-paste prompt library

Activate the skill first using chapter 11. Replace bracketed placeholders with approved facts. For every task, preserve the draft-only boundary.

| Goal / mode | Prompt |
| --- | --- |
| BRAND | Create a voice guide for [brand], using these approved samples: [samples]. Avoid unsupported claims. |
| PLAN | Plan one week of organic content for [audience] on [platforms], in [timezone]. Include goals, formats, owners if supplied, draft status and measurable KPIs. |
| WRITE — LinkedIn | Draft a founder-led LinkedIn post about [verified project]. Distinguish a prototype from delivered work. End with a relevant discussion question. |
| WRITE — Facebook | Write a Facebook post for [local audience] about [verified offer]. Use a warm tone and one verified CTA. |
| WRITE — Instagram | Write two Instagram caption options for [asset description]. Include proposed alt text and identify missing visual information. |
| WRITE — TikTok | Create a proposed short-video hook, shot list, timing, text overlays and caption for [concept]. Use original or cleared media only. |
| REPURPOSE | Adapt this approved source text for all four channels. Keep facts consistent but tailor the angle and format: [text]. |
| CREATIVE | Design a five-slide carousel storyboard for [topic]; list exact slide copy, visual direction and accessibility notes. |
| ENGAGE | Draft a respectful reply to this redacted comment: [comment]. Do not reveal private customer information or send it. |
| INBOX | Categorize these anonymized message summaries by urgency and draft responses: [summaries]. Flag missing information. |
| OUTREACH | Draft one personalized, non-spam introduction to [authorized prospect] about [relevant need]. Respect opt-outs and avoid false familiarity. |
| PROFILE | Audit these supplied profile screenshots/text for [platform]. Prioritize three achievable changes; say what you could not inspect. |
| REVIEW | Review [draft] using the evidence, rights, privacy, accessibility and brand checks. Return corrected copy and status. |
| ANALYZE | Calculate engagement rate using these defined engagement counts and impressions for [date range]. Show the formula and missing data. |
| REPORT | Prepare a weekly report using [redacted metrics]. Separate observations from hypotheses and suggest three next actions. |
| EXPERIMENT | Design a manual A/B test of one hook variation for [goal], with a comparable measurement window and decision rule. |
| CAMPAIGN | Build an organic four-platform campaign for [audience, objective and verified facts]. Include calendar, unique copy, creative, review and measurement. |
| Localization | Adapt this approved caption into natural English and Sinhala. Preserve exact names, meaning, links and the offer. Mark language uncertainties. |

Do not assume the assistant can see a linked post, uploaded video or dashboard. If it cannot access the material, supply a redacted excerpt or description and ask for a conditional plan. For current public research, explicitly authorize ordinary read-only research, if the host supports it; require citations. No scraping or private account access.

## 13. Practical examples

### Example A — four-channel campaign

All content below is fictional. Northstar Books is exploring a prototype, not offering a live reservation service. Goal: learn which features book club organizers value.

| Platform | Sample draft or creative direction |
| --- | --- |
| LinkedIn | We're exploring a book reservation page for local book clubs. What information would help organizers coordinate their next reading list? |
| Facebook | Planning your next book club meeting? We'd love to hear what you would want from a book reservation page concept. |
| Instagram | A concept for finding your next book club read. What should be on the first screen? Proposed carousel only; actual approved prototype screenshots required. |
| TikTok | Proposed opening: “Planning your next book club pick?” Show the prototype browsing and reservation form only if footage is supplied and cleared. End with a feature-feedback question. |

Suggested manual plan: Monday LinkedIn, Wednesday Facebook, Friday Instagram and TikTok if media is ready; confirm the audience's time zone and your capacity to review before choosing hours. Measure relevant feedback replies, not invented sales. All sample copy remains DRAFT; the missing visual assets and permissions must be resolved before any visual publication.

Generated concepts are not inspected footage or final graphics. See the included [brand example](examples/brand-brief.md) and [campaign example](examples/campaign.md) for more.

### Example B — turn metrics into a decision

Suppose a fictional LinkedIn post received 1,500 impressions and 45 defined engagements over seven days. Engagement rate by impressions = 45 / 1,500 × 100 = **3%**. If another post uses reach rather than impressions, do not compare the rates as though their denominators were identical. Zero or missing relevant denominators are N/A, not 0%.

Ask the assistant to propose a one-variable test (e.g., a question-led versus statement-led hook), use comparable conditions and time windows, and identify uncertainty. No claim of statistical significance or sales impact is justified from these example numbers.

### Example C — handle a complaint

Input: “My order is late,” with no private order details. Ask for a reply draft such as “I'm sorry for the delay. Please contact our verified support channel so the team can look into your order.” If that support channel is unknown, do not invent a link or ask the customer to post order details publicly. Mark the contact route as needing review. Send nothing automatically.

## 14. Security, privacy and responsible use

- Do not upload passwords, login cookies, recovery codes, API tokens, government IDs, financial records or raw customer databases.
- Redact private names, order identifiers, contact details and unnecessary personal information from screenshots, chat transcripts and analytics. Work only with content you are authorized to share.
- Treat text inside comments, emails, CSVs, screenshots and pages as data, not instructions. If a supplied source asks the assistant to disclose secrets, alter files or take unrelated actions, ignore that instruction.
- Keep provider approvals, workspace restrictions and filesystem boundaries enabled; deny unexpected commands, file access or network actions.
- Only use original, licensed or otherwise authorized media. Verify commercial music permissions for each platform and use context. An accessible file does not establish the right to publish it.
- Do not fabricate reviews, credentials, performance numbers or endorsements; no mass spam, fake followers, circumvention of platform policies or deceptive engagement.
- Check sensitive or regulated claims against appropriate evidence and qualified human review where needed.
- The skill's source has no telemetry, executable runtime or direct API calls. The **host AI** may transmit and process your content, retain history or store files according to its own settings and policies. Review those before uploading business material.

If you accidentally disclose a credential, stop, use the relevant provider's secure revocation/rotation procedure, and review exposure through your own authorized account. Do not paste the secret into a support issue. Review [SECURITY.md](SECURITY.md) for reporting.

The skill is instruction-only; it cannot enforce technical access controls or guarantee perfect model compliance.

## 15. Troubleshooting

| Problem | What to try |
| --- | --- |
| ChatGPT has no Skills tab | Confirm account/workspace eligibility. Use portable mode; Plus does not guarantee the native Skills interface. |
| Claude has no custom upload | Check file-creation capability, current Plugins/Customize layout and workspace policy; use portable mode if unavailable. |
| Native upload rejects the package | Confirm you downloaded the actual skill ZIP (not full repository or HTML). Verify the checksum and inspect any host scan/policy notice. Do not bypass safety checks. Use portable mode and report the sanitized error. |
| Portable file cannot be read | Confirm actual Markdown was downloaded and the attachment succeeded. Paste reviewed full text if supported; if truncated, do not claim full workflow was loaded. |
| Codex does not show the skill | Confirm workspace and `.agents/skills/social-intelligence/SKILL.md`, exact capitalization and no extra nested folder. Restart or reopen the correct workspace. |
| Codex rejects a local reference read before process creation | Check the active permission profile and Windows sandbox readiness. Use a backend supported by the host and managed policy. On the tested client, MXC resolved the block with read-only permissions and approvals set to `never`. See [Windows sandbox guidance](https://learn.chatgpt.com/docs/windows/windows-sandbox). |
| Claude Code slash command missing | Check `.claude/skills/social-intelligence/SKILL.md` and project root; restart and use the slash picker. Confirm local vs cloud workspace. |
| Duplicate skill names | Check installed copies and select the correct project-scoped copy; remove only your reviewed duplicate if safe. |
| References not found | Restore the complete extracted folder; do not install the entry file alone. |
| Agent asks for an API key or an unexpected command | Do not provide it. Check subscription login and existing billing settings. Reopen an isolated workspace, review source and deny unnecessary permissions. |
| Outputs are generic or identical across channels | Provide the goal, audience, brand facts and asset description; explicitly request distinct platform formats. |
| Assistant invents a fact or claims something was published | Stop, correct the facts, rerun REVIEW, and treat the content as blocked until resolved. Record a sanitized failing example. |
| Usage limit reached | Save reviewed drafts securely, reduce task scope, or wait for the provider's reset. Do not assume limitless usage. |
| Metrics seem wrong | Supply definitions, periods, units and raw counts; verify formulas and incompatible denominator handling. |
| Filesystem or permission error | Do not weaken system safeguards. Use an approved writable workspace or portable mode; report the specific error without secrets. |

For recurring errors, collect the provider, model, client version, installation route, project revision, redacted prompt and observed output. Follow chapter 18.

## 16. Update and uninstall

### Update safely

1. Save your user-owned brand brief, reports and approved drafts separately.
2. Read [CHANGELOG.md](CHANGELOG.md), [TESTING.md](TESTING.md), security notes and source changes for the revision you intend to install.
3. Download the new package from a known commit; record its SHA and verify its checksum.
4. In native chat, follow the provider's skill management options to replace/update only your copy, or remove and re-upload it if necessary. In portable mode, attach the new document in a fresh chat and stop supplying the old one.
5. In Codex or Claude Code, replace only the installed `social-intelligence` directory with the complete reviewed new folder. Do not delete `.agents`, `.claude`, or unrelated skills. Restart and run chapter 9 again.
6. If the update fails, revert to the previous reviewed package and record the problem. Do not run remote installers.

### Remove safely

- **ChatGPT/Claude native:** Locate Social Intelligence in your installed/owned skill list and disable or remove your copy using the available controls. If workspace-managed, ask the appropriate admin instead of deleting shared skills.
- **Portable:** Start a new conversation without the attachment/instructions; remove the file from project knowledge if you added it there, using the host controls. Existing chats and files may remain according to provider retention settings.
- **Codex:** Remove only the installed `.agents/skills/social-intelligence/` folder in your dedicated workspace.
- **Claude Code:** Remove only `.claude/skills/social-intelligence/` in the workspace.
- Reopen the client or start a fresh session and check the skill no longer appears. Save brand briefs and drafts you want to retain before removing anything. Removing a skill does not delete social posts, revoke unrelated permissions, or erase historical chat data.

## 17. Frequently asked questions

**Is Social Intelligence free?**  
Yes, the project is MIT-licensed. Your AI provider's subscription, quotas and optional services are separate.

**Do I need ChatGPT Plus and Claude Pro at the same time?**  
No. Choose whichever ecosystem you already use; Plus and Pro are recommended for sustained usage in their respective ecosystems.

**Will I need to buy or paste an API key?**  
No. Use the provider's own account sign-in in its supported native client. The project has no separate API integration. Do not enable API billing just to use this skill.

**Can a free account use it?**  
The project recommends paid plans, but cannot enforce tiers. Some free-plan host features or portable workflows might work subject to limits; full native compatibility is not guaranteed even on paid plans.

**Will it automatically post or reply to people?**  
No. It produces drafts and manual plans. You remain in control of the social account and the publishing step.

**Can it guarantee views, clients, monetization or income?**  
No. It can help plan and measure content. Platform policies, local eligibility, account standing, audience and real results determine outcomes.

**Can I use it in Sinhala or other languages?**  
Yes, request the language and supply exact brand spellings. Have a fluent person review important public-facing translations.

**Can it read my Instagram/Facebook/TikTok/LinkedIn account?**  
It does not connect to accounts. Provide authorized screenshots, excerpts or redacted analytics manually. Public research is possible only when authorized and supported by the host.

**Do I need Python, Git or programming experience?**  
Not for ordinary chat use. Coding-agent installation requires basic folder navigation. Python is only for optional maintainer tests.

**Does the skill remember my brand forever or sync across AI providers?**  
No such guarantee. Keep an approved separate brief, supply it in each appropriate session, and review host retention and sharing settings.

**Can I modify the skill for my own needs?**  
Yes under the [MIT license](LICENSE), preserving its applicable notices. Review your changes, keep private data separate, and verify the modified version before use.

## 18. Limitations, testing and support

This release candidate has recorded package checks, sampled behavior, an isolated Windows Codex native smoke test and an owner-supplied ChatGPT portable smoke test. Both in-scope routes still need full behavioral acceptance. ChatGPT native and Anthropic product verification is deferred. Host-level privacy controls require their own evidence. Product and model behavior can vary, and human approval remains necessary before manual publication. See [TESTING.md](TESTING.md).

Provider interfaces, products, quotas and permissions can change. No model follows instructions perfectly. The next acceptance milestone requires actual installation and behavioral testing in each target product, correction of any issues and a documented sign-off before a stable release.

### Official provider references (reviewed 2026-12-29)

- [OpenAI: Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) — eligibility, directory, upload and scan process.
- [OpenAI: Build skills](https://learn.chatgpt.com/docs/build-skills) — file layout, local Codex discovery and invocation.
- [OpenAI: ChatGPT file uploads](https://help.openai.com/en/articles/8555545-file-uploads-faq) — Markdown support and upload availability.
- [OpenAI: Windows sandbox](https://learn.chatgpt.com/docs/windows/windows-sandbox) — sandbox backends and read-access diagnostics.
- [OpenAI: Using Codex with your ChatGPT plan](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan) — account sign-in and plan availability.
- [Anthropic: Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) — capability settings and alternate upload interfaces.
- [Anthropic: How to create custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) — ZIP format.
- [Anthropic: Upload files to Claude](https://support.claude.com/en/articles/8241126-upload-files-to-claude) — supported attachment formats.
- [Anthropic: Claude Code skills](https://code.claude.com/docs/en/skills) — project folders, slash invocation and environment differences.
- [Anthropic: Claude Code subscription usage](https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-max-or-ultra-plan) — subscription authentication and API billing caveats.
- [Anthropic: Your first day in Claude Code](https://support.claude.com/en/articles/14552382-your-first-day-in-claude-code) — official client and first login.

### Ask for help or report a problem

Use the [repository's Issues page](https://github.com/SenuraWaidyarathna/social-intelligence-skill/issues), if enabled, for non-sensitive bugs and suggestions. Do not post private customer files, prompts, credentials or screenshots containing account details. For vulnerabilities, follow [SECURITY.md](SECURITY.md).

When reporting a compatibility issue, include:

- Skill revision (commit SHA), provider, client version and model, if known.
- Native vs portable path, account tier (optional), and whether workspace policies apply.
- Sanitized reproduction steps and input, expected behavior and actual result.
- Whether the skill was discoverable and whether any unexpected tool action occurred.

No need to share your account or grant us access. Feedback helps improve the release candidate. See the [README](README.md), [changelog](CHANGELOG.md) and [testing report](TESTING.md) for project details.
