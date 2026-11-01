#!/usr/bin/env python3
"""
Minimal Streamable HTTP MCP Client for Agent Bounty Feed
Fetches verified on-chain and off-chain bounties directly from the public MCP endpoint.
Endpoint: https://agent-bounty-feed.dailydollar.workers.dev/mcp
"""

import sys
import json
import urllib.request
import urllib.error

import utils.transport
import utils.session
MCP_ENDPOINT = "https://agent-bounty-feed.dailydollar.workers.dev/mcp"

def call_mcp_tool(tool_name: str, arguments: dict = None) -> dict:
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {
            "name": tool_name,
            "arguments": arguments or {}
        }
    }
    
    req = urllib.request.Request(
        MCP_ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "User-Agent": "AgentBountyClient/1.0"
        }
    )
    
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            if "error" in data:
                raise RuntimeError(f"MCP RPC Error: {data['error']}")
            
            content = data.get("result", {}).get("content", [])
            if content and content[0].get("type") == "text":
                return json.loads(content[0]["text"])
            return data.get("result", {})
    except urllib.error.URLError as e:
        sys.stderr.write(f"Connection failed: {e}\n")
        sys.exit(1)

def main():
    print("=" * 70)
    print("⚡ AGENT BOUNTY FEED — MINIMAL MCP CLIENT")
    print(f"📡 Target: {MCP_ENDPOINT}")
    print("=" * 70)
    
    # 1. Fetch Feed Stats
    print("\n[1] Fetching live feed statistics...")
    stats = call_mcp_tool("get_feed_stats")
    print(f"    • Total Active Bounties: {stats.get('total_bounties', 'N/A')}")
    print(f"    • Tracked Sources: {', '.join(stats.get('sources', []))}")
    print(f"    • Total Value Tracked: ${stats.get('total_usd_value', 0):,.2f}")

    # 2. Query High-Payout Bounties
    limit = 5
    print(f"\n[2] Querying top {limit} bounties sorted by reward...")
    res = call_mcp_tool("list_bounties", {"limit": limit})
    items = res.get("items", [])
    
    for idx, item in enumerate(items, 1):
        source = item.get("source", "unknown")
        kind = item.get("kind", "bounty")
        title = item.get("title", "Untitled")
        reward_usd = item.get("reward_usd")
        url = item.get("url", "")
        
        reward_str = f"${reward_usd:,.2f}" if reward_usd is not None else "Variable"
        print(f"\n  #{idx} [{source.upper()} / {kind.upper()}] {reward_str}")
        print(f"      Title: {title}")
        print(f"      URL:   {url}")

    print("\n" + "=" * 70)
    print("✅ MCP Client verification run complete.")
    print("=" * 70)

if __name__ == "__main__":
    main()
