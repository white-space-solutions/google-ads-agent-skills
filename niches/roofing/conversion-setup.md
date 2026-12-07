# Conversion setup for roofing contractors

The playbook rule is "measure qualified leads, not form fills". This is how to do that for a roofing business. See `docs/playbook/02-conversion-tracking.md` for the general rules.

## 1. Define the stages

Write these down and agree on them with whoever runs sales. Use the CRM's own status names (AccuLynx, JobNimbus, Roofr, ServiceTitan, GoHighLevel and others all support stages).

| Stage | Definition (adapt) | Google Ads action | Primary? |
|---|---|---|---|
| Lead | Form submit or a call over 60 seconds | Lead (website form) and calls | Primary at launch |
| Inspection booked | Homeowner in the service area, owns the house, inspection on the calendar | Inspection Booked (offline upload) | Primary once volume allows |
| Inspection done | Someone was on the roof and gave an estimate | Inspection Done (offline upload) | Secondary |
| Claim filed | Insurance jobs only: the homeowner filed a claim after the inspection | Claim Filed (offline upload) | Secondary |
| Signed | Signed contract | Signed Job (offline upload) | Secondary |
| Installed | Job complete and paid | Job Installed (offline upload) | Secondary |

Secondary actions are still reported, so you can see cost per inspection and per signed job, but bidding does not chase them.

## 2. Set stage values from your numbers

Repair and replacement are different businesses. Keep two values: a replacement job can be ten or more times a repair.

Value of a stage = (share of that stage that becomes a signed job) x (average gross profit per signed job).

Worked example (replace with the client's last 6 to 12 months):

| | Replacement | Repair |
|---|---|---|
| Average gross profit per signed job | $4,000 | $400 |
| Inspection booked to signed | 30% | 50% |
| Inspection done to signed | 40% | 60% |

| Stage | Replacement value | Repair value |
|---|---|---|
| Inspection booked | $4,000 x 30% = $1,200 | $400 x 50% = $200 |
| Inspection done | $4,000 x 40% = $1,600 | $400 x 60% = $240 |
| Signed | $4,000 | $400 |

If the CRM cannot tell repair from replacement at the booking stage, use one blended value and send the real job value at Signed.

Write the values down with the date and the numbers behind them. Change them at most once a quarter. Every change makes value-based bidding re-learn.

## 3. Send CRM outcomes back to Google

The click ID has to travel with the lead:

1. **Auto-tagging on** in Google Ads (adds `gclid` to every ad click).
2. **The landing page form stores** `gclid`, `gbraid`/`wbraid`, UTM source/medium/campaign/term and the page or variant in hidden fields.
3. **The CRM keeps those fields** on the lead or job record.
4. **When the job changes stage**, send an offline conversion upload: the click ID, the conversion action name, the time of the stage change and the value. Use the CRM's native integration, Google Ads Data Manager, Zapier, Make or n8n, or a script against `ConversionUploadService`.
5. **Turn on enhanced conversions for leads** and send hashed email and phone too.

Rules that save you later:

- **One pipeline per conversion action.** Never two tools uploading "Inspection Booked".
- **Lookback window of 90 days** on every offline action. Insurance jobs take weeks from inspection to claim approval to signature. Uploads for clicks older than the window are rejected.
- **Upload within a day** of the stage change.
- **Check uploads daily** (`scripts/conversion_health.py`): failures are silent otherwise.

## 4. Calls

Most roofing leads call, and leak and storm leads call even more. Count them once:

- Use **one** call-tracking source for website calls (Google forwarding numbers, CallRail, or the phone system's integration), and the call asset for calls from the ad itself.
- Count a call as a lead only above a duration threshold (60 to 90 seconds) to skip wrong numbers, suppliers and solicitors.
- Make sure calls create CRM leads with the click ID or tracking number attached.
- Local Services Ads leads come in through the LSA dashboard and the API. Keep them out of the Search conversion actions and report them side by side.

## 5. Test it end to end before launch

1. Open the landing page with `?gclid=TEST-123` in the URL.
2. Submit the form. Confirm the CRM record has the click ID and UTMs.
3. Move the test lead to "inspection booked" and confirm the upload fires (Google rejects the fake click ID, which proves the pipe works). Delete the test lead.
4. Place a test call and confirm it lands in the CRM with its source.
