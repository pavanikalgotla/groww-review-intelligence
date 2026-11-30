# Export the actual n8n workflow

The workflow JSON must come from your own n8n workspace; it cannot be reconstructed faithfully from this README.

1. Open your Groww review-intelligence workflow in n8n.
2. Open the workflow menu (usually the three-dot menu) and choose **Download** or **Export**.
3. Save the exported `.json` file.
4. Inspect it before committing. Remove embedded secrets, private webhook URLs, credential values and personal data.
5. Add the cleaned file here as `workflow/groww-review-intelligence.n8n.json`.
6. Do not include API keys. Recreate credentials separately in n8n.
7. Test importing the cleaned JSON into a separate workflow before relying on it.

The workflow has a human approval form and an approval gate. Google Docs/Notes append and Gmail draft creation must not be described as complete until those nodes are implemented and tested.
