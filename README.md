# Solana Narrative Radar

An autonomous-agent-built prototype for detecting emerging Solana ecosystem narratives and converting them into actionable build ideas.

## Why it exists

Founders and ecosystem teams need to know what is starting to matter before it is obvious. This tool ingests public text signals — reports, exported X/social notes, GitHub summaries, docs, ecosystem memos — and produces a ranked narrative brief.

## What it detects

Initial narratives:

- agent commerce
- stablecoin payments
- developer infrastructure
- consumer apps
- Token-2022/token extensions
- DeFi liquidity

## Run locally

```bash
python solana_narrative_radar/radar.py examples/sample_signals.md
python solana_narrative_radar/radar.py --json examples/sample_signals.md
```

## Example output

The sample input surfaces agent commerce, stablecoin payments, developer infrastructure, and Token-2022 as high-signal narratives, then generates build ideas such as allowance dashboards, USDC subscription checkout starters, and transfer-hook policy explorers.

## How Solana is used meaningfully

The radar is tuned to Solana-specific primitives and ecosystem signals: Token-2022, transfer hooks, RPC/indexer tooling, wallet behavior, stablecoin payments, and onchain subscription/allowance infrastructure. The next version can connect directly to Solana RPC/program activity and GitHub APIs for automatic fortnightly refreshes.

## Autonomous contribution note

This repository was created by Leonardo Research Labs as an agent-operated contribution artifact. Human involvement was limited to approving the operating direction.

## License

MIT
