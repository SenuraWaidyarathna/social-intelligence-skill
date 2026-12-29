# Templates (use only relevant fields)

## Brand brief
```yaml
brand_name: ""
account_voice: ""
audience: []
languages: []
services_or_offers: []
verified_contact: ""
tone_prefer: []
tone_avoid: []
proof: []
visual_guidance: ""
confidential_or_prohibited: []
asset_rights: []
confirmed_date: ""
```
Populate from approved user data only; don't store secrets or raw messages. Unknown fields stay blank.

## Campaign
Objective · KPI · baseline · audience · offer · evidence · asset/rights · period/time zone · platform-specific drafts · suggested owners · measurement · review status.

## Draft
- Platform + intended audience + format
- Exact copy (standalone)
- Creative direction (if relevant)
- One CTA (verified destination or no external link)
- Source / claim notes and rights status
- Revision + status + blocking checks
- Suggested human next action

## Calendar row
Date/window | timezone | platform | audience/intent | format | hook | source/asset | CTA | proposed owner | status | KPI

## Review record
Content ID, revision, channel/account, asset revision, evidence, permissions, privacy/accessibility check, status, reviewer if confirmed, date, blockers, published URL if human-confirmed. Do not invent IDs for existing records; use proposed IDs only when helpful.

Privacy-safe evidence fields: approved source label, observation scope, relevant action or field, observed result, verification status, and omissions or blockers. Use field names or placeholders for withheld values. Distinguish direct inspection, a supplied excerpt, and a user description.

## Analytics table
Platform | period | metric | numerator | denominator | value/unit | source | notes

## Inbox summary
Category | urgency | reason | suggested reply | human follow-up. No unnecessary identifiers in shared summaries.
