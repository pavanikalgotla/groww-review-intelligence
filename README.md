# Groww Review Intelligence — AI Workflow Prototype

An n8n-based prototype that analyses public Groww Google Play reviews and prepares a weekly product pulse, customer-feedback themes and a fee-clarity summary for human review.

## What it does
1. Accepts a CSV upload of normalized Google Play reviews.
2. Parses and cleans review rows.
3. Batches reviews before sending them to Groq for AI-assisted classification.
4. Consolidates theme evidence and drafts a weekly product pulse and fee explainer.
5. Presents the generated output for human review and approval.

The supplied source export contains 2,126 records across 43 batches, dated 6 September 2026 to 25 November 2026. This repository includes a small, 10-row example CSV, not the full export.

## Repository contents
- `data/sample_reviews.csv` — small example dataset with 2 records for each rating from 1 to 5.
- `sources/source-list.md` — public review and official Groww reference URLs.
- `workflow/EXPORT_WORKFLOW.md` — how to export and add the actual n8n workflow JSON.
- `PROJECT_STATUS.md` — current implementation status.

## How to run
### Prerequisites
- n8n Cloud or a self-hosted n8n instance.
- A Groq API key.
- The exported n8n workflow JSON.
- A CSV with columns: `review_id`, `date`, `rating`, `text`, `app_version`, `language`, `country`.

### Setup
1. Export the workflow from your n8n workspace using `workflow/EXPORT_WORKFLOW.md`.
2. Import the JSON into n8n if setting up a fresh instance.
3. Create an n8n Header Auth credential for Groq:
   - Header name: `Authorization`
   - Header value: `Bearer YOUR_GROQ_API_KEY`
4. Attach that credential to the Groq HTTP Request node(s). Never hardcode the key or commit it.
5. Check batch size and Groq rate limits before running the full dataset.
6. Open the workflow upload form and submit `data/sample_reviews.csv` for a small test.
7. Inspect the generated pulse, fee explainer and approval form before processing a larger file.

## Where human approval happens
Human review happens at the n8n node named **Review and Approve Actions**, followed by the **Approval Gate** IF node. The reviewer inspects the generated pulse and chooses whether to proceed.

**Important implementation status:** the approval form and gate exist in the workflow. Google Docs/Notes append and Gmail draft-creation actions have not yet been implemented and verified. Do not describe these actions as working yet. No email is auto-sent.

## Fee issue identified from reviews
Review classifications and sample review text indicate customer confusion around brokerage and statutory charges, including questions about charges before order confirmation and deductions noticed after selling shares. Some reviews separately discuss withdrawal timing and MTF-related borrowing/consent; those should not be folded into the equity-delivery fee category.

These are customer-reported concerns, not proof that Groww applied a charge incorrectly. AI-classified batch signals may overlap and are not verified unique-customer counts. Re-check official references before publishing any fee explanation.

## Limitations
- Only a small sample CSV is included, not all 2,126 source records.
- User-generated reviews may be incomplete, inaccurate or unrepresentative.
- AI theme counts are batch-classification evidence signals and may overlap.
- Verify verbatim quotes against source reviews.
- Official pricing and help pages can change.
- Full-dataset execution and end-to-end approval are not yet confirmed.

## Hosting
Host the automation in **n8n Cloud** or a maintained self-hosted n8n instance. Render is not required for this n8n workflow. A separate Streamlit dashboard could be deployed on Render later.

To publish the workflow: import the cleaned JSON, reconnect credentials in n8n, test the upload and approval path, and activate the workflow only after testing. Keep form/webhook URLs private unless public submissions are intended.

## Security
- Never commit API keys, OAuth tokens, credential exports, personal data or n8n secrets.
- Use n8n Credentials for API keys.
- Do not publish the full raw review export unless source terms and privacy implications have been checked.
- Inspect workflow JSON and remove secrets, credential values, private webhook URLs and personal data before committing.
