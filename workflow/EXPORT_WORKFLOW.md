# Workflow export and import

The Groww Review Intelligence application is hosted directly in n8n Cloud. The n8n form trigger is the primary upload interface; a separate Streamlit or other frontend host is not required.

## Before sharing an export publicly

1. Export the workflow JSON from n8n.
2. Remove webhook IDs, credential IDs, account-specific document IDs, email addresses, private webhook URLs, and other personal or secret values.
3. Keep API keys and OAuth tokens in n8n Credentials; never place them in the JSON or GitHub.
4. Set the shared copy inactive so importing it cannot unexpectedly start running.
5. Verify that the JSON imports into a separate workflow.

## After importing into n8n Cloud

1. Reconnect the Groq API credential.
2. Reconnect Google Docs OAuth2 and configure the destination document.
3. Reconnect Gmail OAuth2 and configure the intended recipient.
4. Reconnect the Header Auth credential if using the optional webhook upload trigger.
5. Test the form upload with a small CSV.
6. Confirm that the human approval step gates both the Google Docs append and Gmail draft creation.

The Gmail node creates an unsent draft only. It does not send email.

## Live configuration

The project owner's active n8n Cloud workflow is the source of truth for credentials, webhook URLs, and account-specific destination settings. The repository export is sanitized for sharing and should not contain those values.
