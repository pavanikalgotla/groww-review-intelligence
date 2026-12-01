# Project status

**Hosting: n8n Cloud.** The n8n workflow is the application and user interface; there is no separate Streamlit frontend.

| Component | Status |
|---|---|
| n8n Cloud CSV upload form | Implemented |
| CSV parsing and review cleaning | Implemented |
| Review batching (25 per batch) | Implemented |
| Groq batch classification | Implemented |
| Evidence consolidation | Implemented |
| Weekly Product Pulse and Fee Explainer generation | Implemented |
| Human review form and approval gate in n8n | Implemented |
| Append approved output to Google Docs | Implemented |
| Create unsent Gmail draft | Implemented |
| Automatic email sending | Not included |
| Separate Streamlit frontend | Removed; not required |
| Live workflow | Maintained in the project owner's n8n Cloud workspace |

The sanitized workflow export is stored at `workflow/groww-review-intelligence.n8n.json`. Reconnect credentials and configure account-specific destinations after importing. The live n8n workspace remains the source of truth for credentials and active configuration.
