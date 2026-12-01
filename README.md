# Groww Review Intelligence

An n8n Cloud application that turns uploaded Groww Google Play reviews into product insights, an evidence-based fee explainer, and an approval-gated weekly product pulse.

## Hosting

**The application runs directly in n8n Cloud.** There is no Streamlit frontend, separate web host, or external deployment required. Open the workflow in the project's n8n workspace and use its **Upload Groww Reviews CSV** form trigger to submit a review file.

## How it works

1. Upload a Groww reviews CSV through the n8n form.
2. Parse the CSV, clean the review data, and split reviews into batches of 25.
3. Send each batch to Groq for theme, fee-confusion, and representative-quote analysis.
4. Consolidate the evidence and generate the Weekly Product Pulse, Fee Explainer, notes, and Gmail draft content.
5. Review the generated outputs in the n8n human-approval form.
6. If approved, append the approved pulse to the configured Google Doc and create an **unsent Gmail draft**.
7. If rejected, downstream Google Docs and Gmail actions do not run.

The workflow also includes a webhook trigger for programmatic CSV uploads. The n8n form is the primary user interface.

## Repository contents

- `workflow/groww-review-intelligence.n8n.json` — sanitized workflow export.
- `workflow/EXPORT_WORKFLOW.md` — safe import, credential, and setup instructions.
- `data/sample_reviews.csv` — small example dataset.
- `sources/source-list.md` — review and official Groww reference URLs.
- `PROJECT_STATUS.md` — implementation status.

## Setup and credentials

Import the sanitized workflow into n8n Cloud, or use the already-configured workflow in the project owner's workspace.

Reconnect/configure these credentials in n8n:
- Groq API credential for review analysis and report generation.
- Google Docs OAuth2 credential for appending approved content.
- Gmail OAuth2 credential for creating an unsent draft.
- Header Auth credential for the optional webhook trigger, if that trigger is used.

Configure the destination Google Doc and intended email recipient in their respective nodes. Keep API keys, OAuth tokens, credential exports, private webhook URLs, and personal account details out of GitHub.

## Evidence and limitations

- The workflow processes the CSV supplied by the user; the sample CSV is only an example.
- AI-classified batch signals are not necessarily unique-review counts.
- Verify representative quotes against source reviews before publication.
- Fee explanations should be checked against the linked official Groww sources; do not infer rates or amounts from review text.
- The Gmail node creates a draft only. It does not send email automatically.
- Human approval remains inside n8n.

## Hosting and deployment

No Streamlit, Render, Railway, Python runtime, or separate frontend deployment is required. n8n Cloud hosts the upload form, orchestration, approval step, and downstream actions.
