"""Command-line entrypoint: `delegguard`."""
from __future__ import annotations

import argparse
import json
import sys
from typing import Optional, Sequence

from .core import MAINNET, analyze, fetch_token_accounts


def main(argv: Optional[Sequence[str]] = None) -> int:
    p = argparse.ArgumentParser(prog="delegguard",
                                description="Find active SPL token delegations (drain risk).")
    p.add_argument("wallet", nargs="?", help="wallet address (live lookup)")
    p.add_argument("--file", help="offline: JSON token accounts")
    p.add_argument("--rpc", default=MAINNET)
    p.add_argument("--json", action="store_true")
    args = p.parse_args(argv)

    try:
        if args.file:
            with open(args.file, encoding="utf-8") as f:
                accounts = json.load(f)
        elif args.wallet:
            accounts = fetch_token_accounts(args.wallet, args.rpc)
        else:
            p.error("provide a wallet address or --file")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 3

    rep = analyze(accounts)
    if args.json:
        print(json.dumps(rep.to_dict(), indent=2))
    else:
        n = len(rep.delegations)
        flag = " ⚠️" if n else " 🟢"
        print(f"\n🛡️ delegguard — {rep.total_accounts} token accounts · "
              f"{n} active delegation(s){flag}\n")
        for d in rep.delegations:
            print(f"  ⚠️ mint {d.mint[:8]}…")
            print(f"     delegate: {d.delegate[:12]}…  can move up to {d.amount} "
                  f"(revoke if unknown)")
        print()
    return 2 if rep.delegations else 0


if __name__ == "__main__":
    sys.exit(main())
