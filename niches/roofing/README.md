# Niche pack: residential roofing contractors

For roofing companies that run Google Ads to reach homeowners who need a roof replaced, a leak repaired, or storm damage inspected. Commercial roofing is covered as an optional campaign with its own budget and page.

New account? Start with `launch-plan.md`. Set `niche: roofing` in the client yaml and the scripts pick up:

| File | Used by | What it is |
|---|---|---|
| `negatives.yaml` | `negatives_init.py` | Themed starter lists (phrase match) and where each attaches |
| `allow-list.txt` | gates G3, audit, search term review | Homeowner searches that must never be blocked |
| `intent.yaml` | gate G4, search term review | Regex that recognises a real roofing customer search |
| `seed-keywords.txt` | `keyword_ideas.py --seeds-from-niche` | Seeds for Keyword Planner |
| `keyword-themes.md` | keyword-research skill | Campaign and ad group architecture by intent |
| `ad-copy.md` | generate-ads skill | Angles, proof rules and the insurance and deductible compliance rules |
| `benchmarks.md` | audit skill | Published 2025 to 2026 cost per lead and CPC ranges, and what to judge on |
| `launch-plan.md` | new accounts | Budget, launch order, bidding, Local Services Ads and the first 90 days |
| `storm-plan.md` | weekly routine, storm season | What to do in the days after a hail or wind event |
| `campaign-template.yaml` | build-campaign | A complete Roof Replacement Search campaign spec: two ad groups, keywords, RSAs, assets, schedule |
| `conversion-setup.md` | conversion-tracking-audit skill | Lead stages, separate values for repair and replacement, insurance timelines, calls |
| `landing-pages.md` | landing-page-check skill | Page per theme, above-the-fold checklist, tracking fields |

## How homeowners search for a roofer

Intent tiers, highest value first:

1. **Replacement intent.** "roof replacement", "new roof cost", "roofing company near me", "roofers {city}". Largest jobs; the core of most accounts.
2. **Storm and insurance.** "hail damage roof", "storm damage roof repair", "roof insurance claim", "free roof inspection after hail". Volume swings with the weather. Often the best leads in the weeks after a storm, because insurance pays for most of the job.
3. **Leaks and emergencies.** "roof leak repair", "emergency roof tarp", "roof leaking during rain". Urgent and call-heavy. Smaller tickets, but a good repair often turns into a replacement.
4. **Repairs and maintenance.** "roof repair near me", "missing shingles repair", "roof flashing repair". Lower ticket. Judge on cost per booked inspection, not cost per lead.
5. **Material-specific.** "metal roof installation", "metal roof cost", "standing seam". Only if the client installs them; usually higher ticket and fewer competitors.
6. **Commercial.** "commercial roofing contractor", "flat roof repair", "TPO roofing". Different buyer (property managers, owners), different sales cycle. Own campaign, own page, own budget.

## Words that look like junk but are customers

These get blocked by mistake. Do not put them in a negative list as bare words:

- **insurance, claim, adjuster, deductible**: storm customers ("roof insurance claim help", "roof adjuster inspection").
- **cost, price, how much, estimate, calculator**: replacement shoppers ("roof replacement cost", "new roof price"). They convert more slowly but they are real.
- **free**: "free roof inspection" is the core offer of most roofers. Block "free roof" scams on the copy side (`ad-copy.md`), not in negatives.
- **hail, storm, wind, tree**: storm damage searches.
- **shingles**: "replace shingles", "missing shingles repair". Block the shopping form ("shingles for sale", "bundle of shingles") instead.
- **near me, best, top rated, reviews of roofers near me**: people choosing a roofer. Block reviews of *named companies* in the research list, not the word "reviews" alone on generic campaigns.

Block the DIY and shopping forms instead: "how to install shingles", "shingles for sale", "roofing nails", "roof sealant", "flex seal".

## Campaign roles

The scripts map campaigns to roles by name prefix (`campaign_roles` in the client yaml):

| Role | Typical campaigns | Lists attached |
|---|---|---|
| generic | Roof Replacement, Roof Repair, Metal Roofing | Master, Out of Area, Aggregators & Retail, Competitors, Research |
| storm | Storm Damage, Insurance Claims | Master, Out of Area, Aggregators & Retail, Competitors, Research |
| emergency | Roof Leak, Emergency Tarp | Master, Out of Area, Aggregators & Retail, Competitors, Research |
| commercial | Commercial Roofing | Master (without the Commercial work group), Out of Area, Aggregators & Retail, Competitors, Research |
| competitors | Competitors | Master, Out of Area, Aggregators & Retail |
| brand | Branded | Master, Out of Area, Aggregators & Retail, Competitors |

Example `campaign_roles` block:

```yaml
campaign_roles:
  generic: ["Roof Replacement", "Roof Repair", "Metal Roofing"]
  storm: ["Storm Damage", "Insurance"]
  emergency: ["Roof Leak", "Emergency"]
  commercial: ["Commercial"]
  competitors: ["Competitors"]
  brand: ["Branded"]
```

Plus the client's own brand as a phrase negative on generic and competitor campaigns, so brand searches go to the brand campaign at brand CPCs.

If the client does not do commercial work, leave out the commercial role and keep the "Commercial work" group in the Master list. If it does, delete that group from Master (the commercial campaign needs those searches) and add homeowner words as campaign negatives on the commercial campaign only: house, home, homeowner, residential, shingle, asphalt. They are not in a shared list because the residential campaigns depend on those words.

## Two things that differ from other lead gen niches

- **Demand follows the weather.** A hail storm can multiply searches in the affected zip codes for weeks. Keep a Storm campaign built and paused, and follow `storm-plan.md` when a storm hits.
- **Local Services Ads compete for the same clicks.** Google's pay-per-lead ads sit above Search ads for "roofer near me". Most roofing accounts should run both. See `launch-plan.md`.
