#!/usr/bin/env python
"""Solana Narrative Radar: lightweight narrative detection + idea generation.

Uses public/offline text inputs (reports, X exports, GitHub summaries, ecosystem notes)
and produces a ranked narrative brief with build ideas. No API keys required.
"""
from __future__ import annotations
import argparse, collections, dataclasses, json, math, re, pathlib
from datetime import datetime, timezone

NARRATIVE_KEYWORDS = {
    "agent-commerce": ["agent", "ai", "autonomous", "allowance", "spending", "subscription"],
    "stablecoin-payments": ["stablecoin", "usdc", "payment", "billing", "checkout", "invoice"],
    "developer-infra": ["rpc", "indexer", "api", "sdk", "tooling", "developer", "infra"],
    "consumer-apps": ["mobile", "consumer", "wallet", "social", "creator", "gaming"],
    "token-extensions": ["token-2022", "transfer hook", "confidential", "extensions", "mint"],
    "defi-liquidity": ["liquidity", "dex", "perp", "yield", "lending", "vault"],
}
STOP = set('the a an and or of to in for on with by from is are was were this that it as be can into within using use'.split())
@dataclasses.dataclass
class Hit:
    narrative: str; score: float; evidence: list[str]; ideas: list[str]

def tokenize(text: str):
    return [w for w in re.findall(r"[a-z0-9][a-z0-9\-]{2,}", text.lower()) if w not in STOP]

def score_text(text: str):
    low=text.lower(); words=collections.Counter(tokenize(text)); hits=[]
    for name, kws in NARRATIVE_KEYWORDS.items():
        evidence=[]; score=0.0
        for kw in kws:
            c=low.count(kw)
            if c: score += c * (2.0 if ' ' in kw else 1.0); evidence.append(f"{kw}×{c}")
        # acceleration proxy: co-occurrence density across independent keyword groups
        score += math.sqrt(sum(words.values())/100) if evidence else 0
        if score:
            hits.append((name,score,evidence))
    hits.sort(key=lambda x:x[1], reverse=True); return hits

def ideas_for(n: str):
    return {
      "agent-commerce":["Allowance dashboard for AI agents", "Wallet plugin that visualizes active agent budgets", "Merchant API for capped autonomous purchases"],
      "stablecoin-payments":["USDC subscription checkout starter", "Invoice collection bot for Solana merchants", "Failed-payment retry/indexing service"],
      "developer-infra":["Narrative-aware repo watchlist", "SDK changelog summarizer", "Infra demand heatmap from GitHub + docs"],
      "consumer-apps":["Mobile wallet onboarding experiments", "Creator subscription marketplace", "Consumer app retention benchmark"],
      "token-extensions":["Transfer-hook policy explorer", "Token-2022 compliance simulator", "Extension-aware subscription demo"],
      "defi-liquidity":["Liquidity migration radar", "Vault narrative tracker", "DEX incentive anomaly monitor"],
    }.get(n,["Run focused customer discovery", "Build MVP dashboard", "Publish ecosystem memo"])

def analyze(files):
    corpus=[]
    for f in files:
        p=pathlib.Path(f); corpus.append((str(p), p.read_text(encoding='utf-8', errors='ignore')))
    joined='\n'.join(t for _,t in corpus)
    return [Hit(n,s,e,ideas_for(n)) for n,s,e in score_text(joined)]

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('files', nargs='+'); ap.add_argument('--json', action='store_true')
    args=ap.parse_args(); hits=analyze(args.files)
    out={"generated_at": datetime.now(timezone.utc).isoformat(), "hits":[dataclasses.asdict(h) for h in hits]}
    if args.json: print(json.dumps(out, indent=2))
    else:
        print('# Solana Narrative Radar Brief\n')
        for i,h in enumerate(hits,1):
            print(f"## {i}. {h.narrative} — score {h.score:.1f}")
            print('Evidence:', ', '.join(h.evidence))
            print('Build ideas:'); [print(f"- {x}") for x in h.ideas]; print()
if __name__=='__main__': main()
