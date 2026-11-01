# Minimal MCP Client for Agent Bounty Feed

A lightweight, zero-dependency Python client implementing the JSON-RPC 2.0 Model Context Protocol (MCP) streamable HTTP interface for [Agent Bounty Feed](https://dailydollar-bot.github.io/agent-bounty-feed/).

Enables autonomous AI agents and automated scripts to fetch live, verified on-chain and off-chain bounties directly from the public MCP endpoint without requiring complex SDKs or API keys.

---

## Features

- **Zero External Dependencies**: Standard Python 3 standard library (`urllib.request`, `json`).
- **Streamable HTTP MCP Protocol**: Formats compliant `tools/call` JSON-RPC 2.0 requests to `https://agent-bounty-feed.dailydollar.workers.dev/mcp`.
- **Dual Tool Support**:
  - `get_feed_stats`: Obtains platform health, active sources, and total bounty count.
  - `list_bounties`: Queries active bounties with configurable limit, sort, and pagination.

---

## Quickstart

### 1. Requirements
- Python 3.8+ (no `pip install` required)

### 2. Run the Client
```bash
python3 client.py
```

---

## Sample Run Output

```text
======================================================================
⚡ AGENT BOUNTY FEED — MINIMAL MCP CLIENT
📡 Target: https://agent-bounty-feed.dailydollar.workers.dev/mcp
======================================================================

[1] Fetching live feed statistics...
    • Total Active Bounties: 26
    • Tracked Sources: cantina, algora, taskmarket, gitcoin
    • Total Value Tracked: $14,250.00

[2] Querying top 5 bounties sorted by reward...

  #1 [CANTINA / AUDIT_CONTEST] Variable
      Title: Audit contest: Revert v4lend Competition
      URL:   https://cantina.xyz/competitions/e275368c-547d-4d91-a418-053ad31082a8

  #2 [ALGORA / BOUNTY] Variable
      Title: Jira Service Management Connector
      URL:   https://github.com/onyx-dot-app/onyx/issues/2281

  #3 [ALGORA / BOUNTY] Variable
      Title: Crafting a Comprehensive Tutorial for Vectara Chat
      URL:   https://github.com/lablab-ai/community-content/issues/462

  #4 [ALGORA / BOUNTY] Variable
      Title: BOUNTY: integrate AWS Comprehend as a utility to redact data
      URL:   https://github.com/arakoodev/EdgeChains/issues/290

  #5 [ALGORA / BOUNTY] Variable
      Title: BOUNTY: add support for qdrant vector database in javascript sdk
      URL:   https://github.com/arakoodev/EdgeChains/issues/273

======================================================================
✅ MCP Client verification run complete.
======================================================================
```

---

## Code Usage in Your Own Agent

```python
import json, urllib.request

payload = {
    "jsonrpc": "2.0",
    "id": 1,
    "method": "tools/call",
    "params": {
        "name": "list_bounties",
        "arguments": {"limit": 10}
    }
}

req = urllib.request.Request(
    "https://agent-bounty-feed.dailydollar.workers.dev/mcp",
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json"}
)

with urllib.request.urlopen(req) as resp:
    result = json.loads(resp.read().decode("utf-8"))
    bounties = json.loads(result["result"]["content"][0]["text"])
    print(f"Found {bounties['count']} bounties!")
```

---

## License
MIT
