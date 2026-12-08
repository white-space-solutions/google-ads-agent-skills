# Landing pages for roofing leads

Read with `docs/playbook/06-landing-pages.md`. Run `scripts/landing_pages.py` before spend goes on.

## One page per theme

| Ad group theme | Page headline idea | First-screen promise |
|---|---|---|
| Roof replacement | Roof Replacement in {City} | Free inspection and a written estimate |
| Roofing company | {City}'s Local Roofing Company | Licensed and insured (if true), real reviews |
| Replacement cost | What Does a New Roof Cost in {City}? | Honest price ranges, then a free estimate |
| Roof repair | Roof Repair in {City} | Fast inspection, fixed price before work starts |
| Roof leak / emergency | Roof Leaking? We Can Help Today | Call now, emergency tarping if needed |
| Storm damage | Hail or Wind Damage? Book a Free Inspection | We document the damage and work with your insurance process |
| Metal roofing | Metal Roof Installation in {City} | Styles, colors, lifespan, estimate |
| Commercial | Commercial Roofing for {City} Property Owners | Inspection and maintenance plans |

## Above the fold

- Headline that repeats the ad's promise and the city.
- A short form: name, phone, address, and one choice (repair, replacement, storm damage, not sure). Every extra field costs leads.
- A clickable phone number on mobile, and the hours it is answered.
- One line of proof you can back up: years in business, roofs installed, review rating, license number where the state issues one.

## Below the fold

- How it works in three steps (book, inspection, written estimate).
- Photos of the client's own jobs. No stock roofs.
- Real reviews with first names and neighborhoods, if you have them.
- Warranty: whose it is, how long, what it covers.
- Financing, if offered, with the lender's required disclosures.
- FAQ: Is the inspection really free? How long does a replacement take? Do you work with insurance? What happens if you find more damage?

## Technical must-haves

- Loads in under 3 seconds on mobile; no pop-ups covering the form.
- Hidden fields for `gclid`, `gbraid`, `wbraid`, UTMs and page variant, saved to the CRM (`conversion-setup.md`).
- Thank-you state that fires the Google Ads lead conversion once, not on every page view.
- No navigation menu that leads away from the form. Keep a footer with the business name, address, license number and privacy policy.
- Business name and logo match the ad's business name asset.

## Compliance

- No offer to pay, waive or rebate the deductible, anywhere on the page (`ad-copy.md`).
- No "free roof" or "insurance pays for it". No promise to negotiate or settle the claim.
- License, insurance, certification and warranty claims only while true, with the details on the page.
- Financing claims follow the lender's rules (rates, terms, "subject to credit approval").
