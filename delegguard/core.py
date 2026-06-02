"""Detect active SPL token-account delegations."""
from __future__ import annotations

import json
import urllib.request
from dataclasses import asdict, dataclass, field
from typing import List

MAINNET = "https://api.mainnet-beta.solana.com"
_TOKEN_PROGRAM = "TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA"


@dataclass
class Delegation:
    token_account: str
    mint: str
    delegate: str
    amount: int  # delegated amount (raw); -1 means unlimited / unknown-large

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class Report:
    total_accounts: int = 0
    delegations: List[Delegation] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {"total_accounts": self.total_accounts,
                "delegations": [d.to_dict() for d in self.delegations]}


def analyze(accounts: List[dict]) -> Report:
    """accounts: list of {pubkey, mint, delegate, delegatedAmount}."""
    rep = Report(total_accounts=len(accounts))
    for a in accounts:
        delegate = a.get("delegate")
        amount = int(a.get("delegatedAmount") or 0)
        if delegate and amount > 0:
            rep.delegations.append(Delegation(a.get("pubkey", ""), a.get("mint", ""),
                                              delegate, amount))
    return rep


def _rpc(url, method, params):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    req = urllib.request.Request(url, body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.loads(r.read()).get("result")


def fetch_token_accounts(owner: str, url: str = MAINNET) -> List[dict]:
    res = _rpc(url, "getTokenAccountsByOwner",
               [owner, {"programId": _TOKEN_PROGRAM}, {"encoding": "jsonParsed"}])
    out = []
    for item in (res or {}).get("value", []):
        info = item["account"]["data"]["parsed"]["info"]
        amt = info.get("delegatedAmount", {})
        out.append({"pubkey": item["pubkey"], "mint": info["mint"],
                    "delegate": info.get("delegate"),
                    "delegatedAmount": amt.get("amount", 0) if isinstance(amt, dict) else amt})
    return out
