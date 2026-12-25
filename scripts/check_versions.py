#!/usr/bin/env python3
"""Verify public Jumi listing versions against versions.json. Stdlib only."""
import json, pathlib, sys, urllib.request

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "jumi-agent-kit-check/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode())

ledger = json.loads((pathlib.Path(__file__).parent.parent / "versions.json").read_text())
fails = []

live = get(ledger["mcp"]["endpoint"])
ok = live["version"] == ledger["mcp"]["live"] and len(live["tools"]) == ledger["mcp"]["tools"]
print(f"MCP live {live['version']} tools={len(live['tools'])} {'OK' if ok else 'MISMATCH'}")
if not ok: fails.append("mcp-live")

reg = get("https://registry.modelcontextprotocol.io/v0.1/servers?search=io.github.jumi-games")
latest = [s["server"]["version"] for s in reg["servers"]
          if s["_meta"]["io.modelcontextprotocol.registry/official"]["isLatest"]]
print(f"MCP registry latest {latest} ledger {ledger['mcp']['registry_latest']}")
if latest != [ledger["mcp"]["registry_latest"]]: fails.append("mcp-registry")

for slug, want in ledger["clawhub_public"].items():
    got = get(f"https://clawhub.ai/api/v1/skills/{slug}")["latestVersion"]["version"]
    print(f"ClawHub {slug} public {got} ledger {want} {'OK' if got == want else 'CHANGED (update ledger)'}")
    if got != want: fails.append(f"clawhub-{slug}")

print("FAIL:", fails) if fails else print("ALL OK")
sys.exit(1 if fails else 0)
