# Project status

This status distinguishes workflow components present in the sanitized n8n export from steps that still require configuration or live validation.

| Component | Status |
|---|---|
| CSV upload form and parsing | Present in workflow export; import test pending |
| Review cleaning and batching (25 per batch) | Present in workflow export; full dataset run not confirmed |
| Groq batch analysis | Present; live credential and run validation pending |
| Consolidation and Product Pulse / Fee Explainer generation | Present; output quality review pending |
| Human review form and approve/reject gate | Present; both paths need end-to-end testing |
| Google Docs append action | Node present in workflow export; OAuth, document ID and successful append test pending |
| Gmail draft creation | Node present in workflow export; OAuth, recipient and successful draft test pending; no send action |
| Sanitized workflow JSON committed to GitHub | Pending verification |
| Public hosted prototype URL | Pending |
| Full 2,126-review execution | Not confirmed |

## Release checklist

- [ ] Commit the sanitized workflow JSON and verify it opens from GitHub.
- [ ] Import it into the target n8n workspace.
- [ ] Reconnect Groq, Google Docs and Gmail credentials.
- [ ] Replace document ID and recipient placeholders.
- [ ] Test with the 10-row sample CSV.
- [ ] Verify rejection stops all downstream actions.
- [ ] Verify approval appends to the intended Google Doc and creates a Gmail draft.
- [ ] Confirm no email is sent.
- [ ] Test the public form URL in a logged-out/private browser.
- [ ] Record a demo of the tested workflow (maximum 3 minutes).
