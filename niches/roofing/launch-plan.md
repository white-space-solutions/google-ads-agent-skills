# Launch plan: a new Google Ads account for a roofing contractor

For an account starting from zero, or one being rebuilt. Read with `keyword-themes.md`, `conversion-setup.md`, `landing-pages.md` and `storm-plan.md`. To build the first campaign, copy `campaign-template.yaml` and use the build-campaign skill.

## Before spending a dollar

1. **Tracking works end to end** (`conversion-setup.md`): a test form lead and a test call show up in the CRM with the GCLID, and the CRM can send booked inspections and signed jobs back to Google.
2. **Landing pages exist** for each theme you launch (`landing-pages.md`) and pass `scripts/landing_pages.py`.
3. **Someone answers the phone** during ad hours, or the call asset is off. Call back web leads within 5 minutes. Leak and storm callers ring the next roofer if nobody picks up.
4. **Negative lists are attached** from day one (negative-keyword-audit skill; seed from `negatives.yaml`, with your cities in `service_area.include_terms` so you never negate your own market).
5. **Locations**: the counties or zip codes the crews work, location option **Presence**.
6. **Ad copy passes the insurance rules** in `ad-copy.md`. No deductible offers anywhere.

## Budget

- Each Search campaign needs to buy 10 to 15 clicks a day to learn. At published roofing CPCs around $10 or more (see `benchmarks.md`), plan on $150 to $400 a day per campaign, more in big metros and after storms.
- If the total budget cannot fund that, launch **one** campaign (Roof Replacement), not three starved ones.
- Plan for 60 to 90 days before judging cost per signed job. Roofing sales cycles run weeks, insurance jobs longer. Judge weeks 1 to 4 on cost per lead and cost per booked inspection.

## Local Services Ads

Google's Local Services Ads (LSA, the "Google Guaranteed" or "Google Screened" units) sit above Search ads for searches like "roofer near me" and charge per lead, not per click.

- Most roofing accounts should run LSA and Search together. LSA catches the "near me" calls; Search covers everything else and gives control over keywords, pages and copy.
- LSA is set up and managed in the Local Services Ads dashboard, not through campaigns in this repo. Verification (license, insurance, background checks) takes weeks: start it before Search launches.
- The Google Ads API can read LSA leads and conversations (`local_services_lead`, `local_services_lead_conversation`) and send lead feedback. Use that to count LSA leads in reports, and dispute junk leads in the dashboard.
- Count each call once. If LSA and Search both show the same customer, the CRM decides which gets credit.

## Order of launch

| Phase | Campaign | Why first |
|---|---|---|
| Before week 1 | Local Services Ads verification | Takes weeks; start early |
| Week 1 | Roof Replacement (generic): replacement, roofing company, cost | Highest value searches |
| Week 1 | Branded (small budget, CPC cap) | Cheap, protects your name from competitors and marketplaces |
| Week 1, paused | Storm Damage | Built and ready; turn on when a storm hits (`storm-plan.md`) |
| Month 2 | Roof Repair, Roof Leak and Emergency | Fills the calendar; repairs lead to replacements |
| Month 2-3 | Metal Roofing, Commercial (if sold) | Separate budgets, separate pages |
| Month 2-3 | Competitors (if budget allows) | Higher CPC; needs its own budget |
| Month 3+ | Performance Max | Only after 30+ booked inspections a month flow back from the CRM |

## Bidding

- Start with **Maximize Conversions** (or Manual CPC on very small budgets), optimizing toward a **lead** action.
- Switch the goal to **inspection booked** once the CRM uploads are reliable and you see 15 to 30 a month.
- Add a target CPA only after about 30 conversions in 30 days on the goal you bid toward.
- Value-based bidding (Maximize Conversion Value, PMax) only once repair and replacement values are set and stable.
- During a storm surge, do not change the bid strategy. Raise the budget with approval and let it run (`storm-plan.md`).

## Seasons

Demand rises in spring and summer and after any hail or wind event, and drops in winter in cold climates. Set budgets by month from the client's own history, and check the weekly routine against the storm calendar, not only the spend pacing.

## First 90 days

| When | Do | Skill |
|---|---|---|
| Daily | Conversion heartbeat | conversion-tracking-audit |
| Twice a week, first month | Search term review; add DIY, shopping and jobs junk, protect homeowners | search-term-review |
| Weekly | Pacing, storm check, one test at a time, change log | ppc-weekly-routine |
| Day 30 | First audit | google-ads-audit |
| Day 30 to 60 | Expand to repair, leak and storm themes from converting search terms | keyword-research |
| Day 60 to 90 | Refresh ads; test a second landing page | generate-ads, landing-page-check |
