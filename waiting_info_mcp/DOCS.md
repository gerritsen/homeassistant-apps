# Waiting.info MCP

This app provides tools for finding theme parks and reading their posted wait times, opening hours, and show schedules from waiting.info.

1. Start the app, then open **Settings > Devices & services**.
2. Under **Discovered**, confirm **Waiting.info MCP** to add it to the Model Context Protocol Client integration. For manual setup, substitute the hostname from the app information page in `http://<app-hostname>:8080/mcp`.
3. Open your conversation agent's options and select **Waiting.info MCP** under **AI tools**. Try asking which rides are open at Efteling and what their wait times are.

The endpoint is internal to Home Assistant by default. To connect a client on your local network, set a host port under **Configuration > Network**, restart the app, and use `http://<home-assistant-host>:<host-port>/mcp`. This endpoint uses plain HTTP without authentication. Use the port mapping only for trusted networks.
