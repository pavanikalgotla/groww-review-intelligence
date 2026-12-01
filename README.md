# Groww Review Intelligence — AI Workflow Prototype

An n8n workflow prototype that turns Groww app reviews into evidence-backed product insights and human-approved follow-up actions.

## Problem

Product teams receive large volumes of app reviews, but manually identifying recurring issues, separating evidence from assumptions, and translating feedback into actionable updates is slow.

This prototype processes a CSV of customer reviews, uses Groq for AI-assisted analysis, and prepares a weekly Product Pulse and a factual fee-confusion explainer for human review.

## Workflow

1. Upload a CSV of normalized app reviews through the n8n form.
2. Parse, clean and batch the reviews (25 reviews per batch; review text is trimmed before analysis).
3. Send batches to Groq for structured theme and evidence extraction.
4. Consolidate the batch results.
5. Generate a weekly Product Pulse and Fee Explainer.
6. Pause for human review and an explicit approve/reject decision.
7. On approval, append the approved content to Google Docs and create a Gmail draft. The workflow does not send email.

## Tech stack

- **n8n** — workflow orchestration, upload form, approval gate and integrations.
- **Groq API** — LLM-powered review analysis and report generation.
- **Google Docs** — append approved product update.
- **Gmail** — create a draft for human editing; no automatic sending.
- **GitHub** — version-controlled project files and sanitized workflow export.

## Repository contents

- `data/sample_reviews.csv` — 10-row sample dataset (2 reviews per rating).
- `sources/source-list.md` — public review and official Groww reference URLs.
- `workflow/groww-review-intelligence.n8n.json` — sanitized n8n workflow export (add after verifying the committed file).
- `workflow/EXPORT_WORKFLOW.md` — workflow export, import and credential setup notes.
- `PROJECT_STATUS.md` — implementation and validation status.
- `render.yaml` — optional Render Blueprint experiment; Render is not required if using n8n Cloud.

The supplied source export contains 2,126 records across 43 batches, dated 6 September 2026 to 25 November 2026. The repository's sample CSV is only a small illustrative subset; the full raw export is not committed.

## Setup

### Prerequisites

- n8n Cloud or a self-hosted n8n instance.
- Groq API key.
- Google Docs and Gmail OAuth credentials connected in n8n.
- CSV with review fields such as `review_id`, `date`, `rating`, `text`, `app_version`, `language` and `country`.

### Configure

1. Import the sanitized workflow JSON into n8n.
2. Create an n8n Header Auth credential for Groq:
   - Header name: `Authorization`
   - Header value: `Bearer YOUR_GROQ_API_KEY`
3. Attach the credential to the Groq HTTP Request nodes. Never hardcode or commit the API key.
4. Connect Google Docs and Gmail OAuth credentials.
5. Replace the Google Doc ID and email placeholders in the relevant nodes with your own values.
6. Run a small test using `data/sample_reviews.csv`.
7. Test both approval and rejection paths. Confirm that rejection does not append a document or create a draft.
8. Confirm that approval appends the expected content and creates a Gmail draft without sending it.
9. Only activate the workflow after successful end-to-end tests.

## Human approval and safety

The workflow contains a **Review and Approve Actions** form followed by an **Approval Gate**. The Google Docs append and Gmail draft nodes are downstream of approval. Gmail is configured to create a draft, not send a message.

Do not claim the integrations are operational until credentials are connected and the approval paths have been tested in the target n8n instance.

## Analysis guardrails and limitations

- Customer reviews are qualitative signals, not proof that a fee was incorrectly charged.
- Theme counts from AI batch analysis may overlap and should not be represented as unique-customer counts unless deduplicated.
- Verify verbatim quotes against source reviews before publication.
- Fee explanations must be checked against current official Groww pricing/help pages and include source links and a last-checked date.
- The 2,126-review full-dataset run has not been confirmed end-to-end.
- The sample CSV is not representative of the complete source export.

## Hosting

The simplest deployment for this project is n8n Cloud. A self-hosted n8n instance can also run on Render, Railway, PikaPods or a VPS, but requires persistent storage, secure configuration and ongoing maintenance. A Streamlit app would be a separate optional dashboard, not a replacement for the n8n automation.

## Security

- Never commit API keys, OAuth tokens, credential exports, personal data or n8n encryption keys.
- Store credentials in n8n Credentials.
- Do not publish the full raw review export unless source terms and privacy implications have been checked.
- Keep public form URLs private unless public submissions are intended.
