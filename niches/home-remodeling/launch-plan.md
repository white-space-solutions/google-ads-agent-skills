# Launch plan: a new Google Ads account for a home remodeler

For an account starting from zero, or one being rebuilt. Read with `keyword-themes.md`, `conversion-setup.md` and `landing-pages.md`. To build the first campaign, copy `campaign-template.yaml` and use the build-campaign skill.

## Before spending a dollar

1. **The pack is trimmed** to the service lines the client sells, and the minimum job size is written down (README, "First: trim the pack").
2. **Tracking works end to end** (`conversion-setup.md`): a test form lead and a test call show up in the CRM with the GCLID, and the CRM can send design consults and signed contracts back to Google.
3. **Landing pages exist** for each service line you launch (`landing-pages.md`) and pass `scripts/landing_pages.py`.
4. **Someone answers the phone** during ad hours, or the call asset is off. Call back web leads within 5 minutes; homeowners are calling several contractors.
5. **Negative lists are attached** from day one (negative-keyword-audit skill; seed from `negatives.yaml`, with your cities in `service_area.include_terms` so you never negate your own market).
6. **Locations**: the counties or zip codes the crews serve, location option **Presence**.

## Budget

- Each Search campaign needs to buy 10 to 15 clicks a day to learn. At published remodeling CPCs (`benchmarks.md`), plan on $100 to $300 a day per campaign, more in high-cost metros.
- Most remodelers cannot fund every service line at once. Launch **the one or two lines with the best margin and capacity**, usually kitchens or baths, then add lines as budget and crews allow.
- Plan for 90 days or more before judging cost per signed contract. Judge weeks 1 to 4 on cost per lead and lead quality (in the service area, above the minimum job size), then on cost per design consult.

## Order of launch

| Phase | Campaign | Why first |
|---|---|---|
| Week 1 | The client's top service line (often Kitchen or Bath) | Best margin and the pages that already exist |
| Week 1 | Branded (small budget, CPC cap) | Cheap, protects your name from competitors and marketplaces |
| Month 2 | Second service line | Once tracking and lead handling are proven |
| Month 2-3 | Whole Home and Additions | Large jobs, low volume; needs consult tracking to judge |
| Month 2-3 | Exterior, Basement (if sold) | Separate budgets, separate pages |
| Month 3+ | Competitors (if budget allows) | Higher CPC; needs its own budget |
| Month 3+ | Performance Max | Only after 30+ design consults a month flow back from the CRM, and with service-line asset groups |
| Optional | Restoration | Only with 24/7 answering; different business, own budget |

## Bidding

- Start with **Maximize Conversions** (or Manual CPC on very small budgets), optimizing toward a **lead** action.
- Switch the goal to **design consult** (or appointment set) once the CRM uploads are reliable and you see 15 to 30 a month.
- Add a target CPA only after about 30 conversions in 30 days on the goal you bid toward.
- Value-based bidding (Maximize Conversion Value, PMax) only once service-line values are set and stable. It is the best fit for remodeling, because job values vary so much.

## Seasons

Interior work (kitchens, baths, basements) is busier in late winter and spring planning months and in fall; exterior work peaks in spring and summer. Use the client's own monthly history to set budgets and to time new service lines.

## First 90 days

| When | Do | Skill |
|---|---|---|
| Daily | Conversion heartbeat | conversion-tracking-audit |
| Twice a week, first month | Search term review; add ideas, DIY, shopping and loan junk, protect homeowners | search-term-review |
| Weekly | Pacing by service line, one test at a time, change log | ppc-weekly-routine |
| Day 30 | First audit | google-ads-audit |
| Day 30 to 60 | Add the next service line from converting search terms and capacity | keyword-research |
| Day 60 to 90 | Refresh ads with new project photos; test a second landing page | generate-ads, landing-page-check |
