# Niche pack: home remodeling contractors

For remodelers, design-build firms and general contractors that run Google Ads to reach homeowners planning a kitchen, bathroom, basement, addition, whole-home or exterior project. Water and fire damage restoration is covered as an optional campaign for firms that also do insurance work.

New account? Start with `launch-plan.md`. Set `niche: home-remodeling` in the client yaml and the scripts pick up:

| File | Used by | What it is |
|---|---|---|
| `negatives.yaml` | `negatives_init.py` | Themed starter lists (phrase match) and where each attaches |
| `allow-list.txt` | gates G3, audit, search term review | Homeowner searches that must never be blocked |
| `intent.yaml` | gate G4, search term review | Regex that recognises a real remodeling customer search |
| `seed-keywords.txt` | `keyword_ideas.py --seeds-from-niche` | Seeds for Keyword Planner |
| `keyword-themes.md` | keyword-research skill | One campaign per service line, ad groups by intent |
| `ad-copy.md` | generate-ads skill | Angles, proof rules, licensing and financing compliance |
| `benchmarks.md` | audit skill | Published cost per lead and CPC ranges, and what to judge on |
| `launch-plan.md` | new accounts | Budget, which service line to launch first, bidding, the first 90 days |
| `campaign-template.yaml` | build-campaign | A complete Kitchen Remodeling Search campaign spec: two ad groups, keywords, RSAs, assets, schedule |
| `conversion-setup.md` | conversion-tracking-audit skill | Lead stages, values per service line, long sales cycles, calls |
| `landing-pages.md` | landing-page-check skill | Page per service line, above-the-fold checklist, tracking fields |

## First: trim the pack to what the client sells

Remodelers differ more than most niches. One firm does kitchens and baths only; another does additions and whole-home work and turns down bathrooms under a set budget. Before you seed anything:

1. Delete the allow-list lines for service lines the client does not sell.
2. Trim `customer_intent` in a copy of `intent.yaml` the same way (for example, remove `siding|windows?|doors?|decks?` for an interior-only firm). Searches for those then show up in search term review as candidates to block.
3. Write down the client's minimum job size. It drives the negatives ("small bathroom", "cheap", "handyman") and the landing page copy.

## How homeowners search for a remodeler

Intent tiers, highest value first:

1. **Contractor intent with a project.** "kitchen remodeling contractors", "bathroom remodel near me", "basement finishing company". The core of most accounts.
2. **Big projects.** "home addition contractors", "whole house remodel", "adu builders", "second story addition". Fewer searches, much larger jobs, long sales cycles.
3. **Cost research.** "kitchen remodel cost", "how much to finish a basement". Slower to convert, but these are buyers. Answer the cost question on the page.
4. **Specific jobs.** "tub to shower conversion", "walk-in shower installation", "load bearing wall removal". Smaller tickets, quick to close, good for filling the calendar.
5. **Exterior.** Siding, windows, decks, sunrooms. Often a separate sales team and margin; give them their own campaign.
6. **Restoration (optional).** "water damage restoration", "fire damage restoration". Emergency, insurance-paid, call-driven. A different business: own campaign, own budget, own page.

## Words that look like junk but are customers

These get blocked by mistake. Do not put them in a negative list as bare words:

- **cost, price, how much, estimate, budget**: buyers doing their homework ("kitchen remodel cost").
- **financing, payments**: "kitchen remodel financing" is a customer. Block the lending forms instead ("home improvement loan", "heloc", "203k loan").
- **contractor, builder, company**: "general contractor near me" is the core search.
- **design, designer**: design-build firms sell design. Block "interior design degree" and "kitchen design app", not "design".
- **small, cheap, affordable**: block only if the client's minimum job size rules them out, and then in the client's own list, not this starter pack.
- **best, reviews, near me**: people choosing a contractor.

Block the ideas, DIY, shopping and loan forms instead: "kitchen ideas", "how to tile", "cabinets for sale", "home improvement loan".

## Campaign roles

The scripts map campaigns to roles by name prefix (`campaign_roles` in the client yaml):

| Role | Typical campaigns | Lists attached |
|---|---|---|
| generic | Kitchen, Bath, Whole Home, Additions, Basement, Exterior | Master, Out of Area, Aggregators & Retail, Competitors, Research |
| restoration | Water Damage, Fire Damage | Master, Out of Area, Aggregators & Retail, Competitors, Research |
| competitors | Competitors | Master, Out of Area, Aggregators & Retail |
| brand | Branded | Master, Out of Area, Aggregators & Retail, Competitors |

Example `campaign_roles` block:

```yaml
campaign_roles:
  generic: ["Kitchen", "Bath", "Whole Home", "Additions", "Basement", "Exterior"]
  restoration: ["Water Damage", "Fire Damage", "Restoration"]
  competitors: ["Competitors"]
  brand: ["Branded"]
```

Plus the client's own brand as a phrase negative on generic and competitor campaigns, so brand searches go to the brand campaign at brand CPCs.

The Master list has a "Commercial work" group. Keep it for a residential-only client; delete it if the client does commercial build-outs and runs a campaign for them.

## Two things that differ from other lead gen niches

- **One campaign per service line.** A kitchen job and a deck job have different values, pages, sales cycles and often different salespeople. Budgets and reports only make sense split that way.
- **Long, high-value sales cycles.** Big remodels take weeks to months from first call to signed contract, and homeowners collect several bids. Track design consults and signed contracts back from the CRM with a 90-day lookback (`conversion-setup.md`), or bidding learns from form fills only.
