# Landing pages for remodeling leads

Read with `docs/playbook/06-landing-pages.md`. Run `scripts/landing_pages.py` before spend goes on.

## One page per service line

| Campaign or ad group | Page headline idea | First-screen promise |
|---|---|---|
| Kitchen remodel | Kitchen Remodeling in {City} | Free design consult, real project photos |
| Kitchen cost | What Does a Kitchen Remodel Cost in {City}? | Honest ranges by scope, then a consult |
| Bathroom remodel | Bathroom Remodeling in {City} | Design to finished bath, one team |
| Shower and tub | Tub-to-Shower Conversions in {City} | Timeline and starting price, if you publish one |
| Accessible bath | Safer Bathrooms for Aging in Place | Grab bars, curbless showers, quick installs |
| Whole home | Whole-Home Renovation in {City} | Design-build process, budget planning |
| Additions and ADUs | Home Additions and ADUs in {City} | Permits handled (if true), design to build |
| Basement | Basement Finishing in {City} | Living space, bath, bedroom; price ranges |
| Exterior | Siding, Windows and Decks in {City} | Product lines, warranty, estimate |

## Above the fold

- Headline that repeats the ad's promise and the city.
- A short form: name, phone, address or zip, project type, and a project budget range. The budget field cuts leads below the minimum job size before they cost a sales call.
- A clickable phone number on mobile, and the hours it is answered.
- One line of proof you can back up: years in business, projects completed, review rating, license number where the state issues one.

## Below the fold

- Project gallery of the client's own work, grouped by service line.
- The process in four or five steps (consult, design, proposal, build, walkthrough), with typical timelines.
- Price ranges or "projects typically start at" for each service line, if the client will publish them.
- Real reviews with first names and neighborhoods, if you have them.
- Warranty and what it covers.
- Financing, if offered, with the lender's required disclosures.
- FAQ: Do you handle permits? How long will we be without a kitchen? Can we live at home during the work? Do you do design?

## Technical must-haves

- Loads in under 3 seconds on mobile; compress gallery images. No pop-ups covering the form.
- Hidden fields for `gclid`, `gbraid`, `wbraid`, UTMs, page variant and service line, saved to the CRM (`conversion-setup.md`).
- Thank-you state that fires the Google Ads lead conversion once, not on every page view.
- No navigation menu that leads away from the form. Keep a footer with the business name, address, license number and privacy policy.
- Business name and logo match the ad's business name asset.

## Compliance

- License, certification (including EPA Lead-Safe) and award claims only while true, with details on the page.
- Financing claims follow the lender's rules ("subject to credit approval", APR disclosures when a rate or payment is shown).
- No implied government, grant or utility program affiliation.
- Photos are the client's own work.
