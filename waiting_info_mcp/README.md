# Waiting.info MCP

Read theme park opening hours, ride wait times and show schedules through Home Assistant conversation agents.

Configure [GHCR access](../README.md) before installing. The server runs internally on port 8080. See [connection instructions](DOCS.md).

## Switching from the local app

Note any host port assigned to the local app, then stop it and disable its automatic startup. Install the catalog app and restore the port mapping if needed. Start the new app and accept MCP discovery. Select its tools in your conversation agent and test a park search before removing the old integration and local app. The server stores no persistent park data.
