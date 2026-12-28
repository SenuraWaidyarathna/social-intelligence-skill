# Analytics and experiments

## Inputs and definitions
Require platform, exact period and timezone if relevant, account/content identifiers as appropriate, source/definition, counts, currency and cost data where applicable. Use user-provided exports/screenshots (redacted) or explicitly authorized public metrics. Never invent missing values. Treat identifiers as private by default. Reconcile duplicates and consistent periods before aggregation. Mark numerator/denominator and unit. Distinguish views, impressions and unique reach. Compare only compatible definitions.

## Calculations
Use data as given; show formula and denominators. Ratio denominator zero or missing -> N/A (not 0%).
- Engagement rate by impressions (%) = relevant defined engagements / impressions × 100.
- Engagement rate by reach (%) = relevant defined engagements / unique reach × 100, label distinctly.
- CTR (%) = link clicks / impressions × 100.
- Video completion rate (%) = completed plays / eligible started plays × 100; use same platform definition.
- Enquiry-to-meeting conversion (%) = unique qualified meetings / unique qualified enquiries × 100; align cohort and period.
- Cost per qualified lead = eligible campaign spend / unique qualified leads, currency specified.
- Click-to-enquiry conversion (%) = attributable qualified enquiries / attributable clicks × 100, only compatible tracking.
- Change (%) = (new - baseline) / baseline × 100; baseline zero -> N/A and show absolute change.
- ROAS = attributable revenue / measured ad spend, with attribution window; never conflate revenue with profit.
- Aggregate rate = sum numerator / sum compatible denominator, not arithmetic mean of rates. Non-additive unique reach cannot be safely summed across audiences without deduplication.

Check negative counts, impossible subsets (e.g. completions > starts), inconsistent units and missing periods; ask for correction or note uncertainty. Do not imply causal effects from observational comparisons.

## Report
Provide concise period summary, goal and source table; content performance ranked by a selected comparable KPI; observations vs. hypotheses; meaningful business measures (qualified leads, meetings, attributed revenue when measured); next 2–3 experiments/actions with suggested owners and deadlines. Avoid precise conclusions from very small samples. For no data, present an instrumentation plan rather than a fictional report.

## Experiment
Use one variable, objective and primary KPI. Define variants, audience/placement conditions, comparable measurement window, data sources, budget only if supplied, decision rule, and limitations. Avoid confounding variables and repeated checking to declare winners. If sample too small or noisy, state inconclusive; do not claim statistical significance without justified method/data. For a real campaign, present a manual test plan. No automated ads or publishing.

## Attribution
Recommend privacy-respecting campaign IDs and user-approved tracking URLs only when needed. Use verified URL bases; distinguish proposed tag from actual recorded traffic. No tracking pixels or data collection setup by this skill. Separate dark/unattributed traffic. Prefer qualified-lead quality and conversion over vanity metrics.
