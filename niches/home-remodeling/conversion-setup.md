# Conversion setup for home remodelers

The playbook rule is "measure qualified leads, not form fills". This is how to do that for a remodeling business. See `docs/playbook/02-conversion-tracking.md` for the general rules.

## 1. Define the stages

Write these down and agree on them with whoever runs sales. Use the CRM's own status names (Buildertrend, JobTread, Houzz Pro, HubSpot, GoHighLevel and others all support stages).

| Stage | Definition (adapt) | Google Ads action | Primary? |
|---|---|---|---|
| Lead | Form submit or a call over 60 seconds | Lead (website form) and calls | Primary at launch |
| Qualified lead | Owns the home, in the service area, a service line the client sells, above the minimum job size | Qualified Lead (offline upload) | Optional middle step |
| Design consult | In-home or showroom consult booked | Design Consult (offline upload) | Primary once volume allows |
| Proposal sent | Written proposal or design agreement delivered | Proposal Sent (offline upload) | Secondary |
| Signed | Signed contract | Signed Contract (offline upload) | Secondary |

Secondary actions are still reported, so you can see cost per consult and per signed contract, but bidding does not chase them.

## 2. Set values per service line

A bathroom and an addition are different businesses. Keep a value per service line, or send the real proposal or contract value when you have it.

Value of a stage = (share of that stage that becomes a signed contract) x (average gross profit per contract for that service line).

Worked example (replace with the client's last 12 months):

| | Kitchen | Bath | Addition |
|---|---|---|---|
| Average gross profit per contract | $18,000 | $9,000 | $45,000 |
| Design consult to signed | 25% | 30% | 15% |

| Stage | Kitchen | Bath | Addition |
|---|---|---|---|
| Design consult | $4,500 | $2,700 | $6,750 |
| Signed | $18,000 | $9,000 | $45,000 |

If the CRM cannot tell service lines apart at the consult stage, use the landing page or campaign the lead came from, or one blended value, and send the real contract value at Signed.

Write the values down with the date and the numbers behind them. Change them at most once a quarter. Every change makes value-based bidding re-learn.

## 3. Send CRM outcomes back to Google

The click ID has to travel with the lead:

1. **Auto-tagging on** in Google Ads (adds `gclid` to every ad click).
2. **The landing page form stores** `gclid`, `gbraid`/`wbraid`, UTM source/medium/campaign/term and the page or variant in hidden fields.
3. **The CRM keeps those fields** on the lead or project record.
4. **When the project changes stage**, send an offline conversion upload: the click ID, the conversion action name, the time of the stage change and the value. Use the CRM's native integration, Google Ads Data Manager, Zapier, Make or n8n, or a script against `ConversionUploadService`.
5. **Turn on enhanced conversions for leads** and send hashed email and phone too.

Rules that save you later:

- **One pipeline per conversion action.** Never two tools uploading "Design Consult".
- **Lookback window of 90 days** on every offline action, the maximum Google allows for click conversions. Large remodels can take longer than that to sign; upload the stages that happen inside the window (consult, proposal) and judge signed contracts in the CRM.
- **Upload within a day** of the stage change.
- **Check uploads daily** (`scripts/conversion_health.py`): failures are silent otherwise.

## 4. Calls

- Use **one** call-tracking source for website calls (Google forwarding numbers, CallRail, or the phone system's integration), and the call asset for calls from the ad itself.
- Count a call as a lead only above a duration threshold (60 to 90 seconds) to skip wrong numbers, suppliers and solicitors.
- Make sure calls create CRM leads with the click ID or tracking number attached.

## 5. Test it end to end before launch

1. Open the landing page with `?gclid=TEST-123` in the URL.
2. Submit the form. Confirm the CRM record has the click ID, UTMs and the service line.
3. Move the test lead to "design consult" and confirm the upload fires (Google rejects the fake click ID, which proves the pipe works). Delete the test lead.
4. Place a test call and confirm it lands in the CRM with its source.
