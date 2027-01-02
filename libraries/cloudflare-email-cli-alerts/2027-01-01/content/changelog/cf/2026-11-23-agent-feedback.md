---
title: Send feedback from the Cloudflare CLI and MCP
description: Use cf feedback send or the submit_feedback MCP tool to report bugs, feature requests, and problems you encounter.
source_url: https://developers.cloudflare.com/changelog/post/2026-11-23-agent-feedback/
last_updated: 2026-11-23
---

# Send feedback from the Cloudflare CLI and MCP

November 23, 2026

## Send feedback from the Cloudflare CLI and MCP

[Cloudflare CLI](https://developers.cloudflare.com/cf/)

Send bug reports, feature requests, and feedback about where you got stuck directly to Cloudflare.

To send a short note with `cf feedback send`, follow the [Cloudflare CLI instructions](https://developers.cloudflare.com/cf/agent-feedback/#send-with-the-cloudflare-cli).

Coding agents connected to the Cloudflare API Model Context Protocol (MCP) server can use the `submit_feedback` tool. The tool requires a `message`, `type`, and `impact`. It accepts optional details such as the task and the expected and actual results. Both options return a submission ID you can share.

For a prompt that looks for blockers and workarounds across a repository, refer to [Review an existing project](https://developers.cloudflare.com/cf/agent-feedback/#review-an-existing-project).
