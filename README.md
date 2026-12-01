# Groww Review Intelligence — Completed n8n Workflow

An n8n workflow that analyses uploaded Groww Google Play reviews and prepares a weekly product pulse, an evidence-based equity-delivery fee explainer, a human approval step, a Google Docs update and an unsent Gmail draft.

## Workflow

1. Upload a normalized Groww reviews CSV through an n8n form.
2. Parse the CSV, retain ratings and review text, and split reviews into batches of 25.
3. Send each batch to Groq for structured theme, fee-confusion and quote extraction.
4. Consolidate the batch evidence and generate the Product Pulse, Fee Explainer and email draft.
5. Present the outputs in a human review form.
6. Continue only when the reviewer selects **Approve**.
7. Append the reviewed outputs to the configured Google Doc.
8. Create an unsent Gmail draft. The workflow does not send email.

## Project status

The workflow has been built and tested by the project owner. It contains 12 n8n nodes covering CSV ingestion, Groq analysis, report generation, human approval, Google Docs append and Gmail draft creation.

The public repository contains the project documentation, sample data and source list. The live workflow remains in the owner's n8n workspace. A shareable workflow export should be sanitized before publication: remove webhook IDs, credential IDs, private document identifiers, email addresses and other account-specific details. Reconnect credentials and configure destination details after importing.

## Repository contents

- `data/sample_reviews.csv` — 10-row example dataset.
- `sources/source-list.md` — review and official Groww reference URLs.
- `workflow/EXPORT_WORKFLOW.md` — safe export/import and credential guidance.
- `PROJECT_STATUS.md` — implementation status.

## Setup and credentials

Use n8n Cloud or a self-hosted n8n instance. The workflow uses:
- Groq API credential for review analysis and report generation.
- Google Docs OAuth2 credential for appending approved content.
- Gmail OAuth2 credential for creating an unsent draft.

After importing a sanitized export, reconnect these credentials in n8n and configure the Google Doc and recipient email in the relevant nodes. Never commit API keys, OAuth tokens, credential exports, private webhook URLs or personal account details.

## Evidence and limitations

- The workflow processes the CSV supplied through its upload form; the repository's sample CSV is only a small example.
- AI theme counts are summed batch evidence signals, not verified unique-review counts.
- Verify verbatim quotes against source reviews before publication.
- Fee explanations must use the linked official Groww sources and must not invent rates or amounts.
- The workflow's Gmail action creates a draft only; it does not send email.

## Hosting

The automation runs in n8n. Render, Railway, Streamlit or another hosting platform is not required for this project when using the existing n8n Cloud workspace.
