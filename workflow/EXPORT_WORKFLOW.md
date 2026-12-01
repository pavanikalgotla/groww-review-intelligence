# Workflow export and import

The completed Groww Review Intelligence workflow is maintained in the project owner's n8n workspace.

## Before sharing an export publicly

1. Export the workflow JSON from n8n.
2. Remove webhook IDs, credential IDs, account-specific document IDs, email addresses, private webhook URLs and any other personal or secret values.
3. Keep API keys and OAuth tokens in n8n Credentials; never place them in the JSON or GitHub.
4. Set the shared copy inactive so importing it cannot unexpectedly start running.
5. Verify that the JSON imports into a separate workflow.

## After importing

1. Reconnect the Groq API credential.
2. Reconnect Google Docs OAuth2 and configure the destination document.
3. Reconnect Gmail OAuth2 and configure the intended recipient.
4. Test the workflow with a small CSV before using a larger dataset.
5. Confirm that the approval form gates both the Google Docs append and Gmail draft creation.

The Gmail node creates an unsent draft only. It does not send email.
