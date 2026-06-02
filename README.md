# delegguard 🛡️🟣

**Did you approve a dApp months ago that can still move your tokens?** On Solana, an SPL token account can have a **delegate** — an address authorized to transfer your tokens up to an approved amount. Forgotten delegations are a quiet drain risk. `delegguard` scans your wallet and lists every active delegation so you can revoke the ones you don't recognize. Zero dependencies.

[![Python](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org)
[![Solana](https://img.shields.io/badge/chain-Solana-9945FF.svg)](https://solana.com)
[![Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen.svg)](pyproject.toml)

```text
$ delegguard 7Np41oeYqPefeNQEHSv1UDhYrehxin3NStELsSKCT4K2

🛡️ delegguard — 22 token accounts · 2 active delegation(s) ⚠️

  ⚠️ mint EPjFWdd5…USDC
     delegate: SomeDApp1111…  can move up to 1000000000 (revoke if unknown)
  ⚠️ mint DezXAZ8z…BONK
     delegate: Drainer9999…  can move up to UNLIMITED
```

## Usage
```bash
delegguard <WALLET_ADDRESS>          # live via public RPC
delegguard <WALLET> --rpc https://...
delegguard --file accounts.json --json
```
Exit code `2` if any delegation is found.

## How it works
Fetches your token accounts (`getTokenAccountsByOwner`, jsonParsed) and reports every account where a `delegate` is set with a non-zero `delegatedAmount`. You revoke from your own wallet — `delegguard` never touches your keys.

## Install
```bash
pip install delegguard
```

## License
MIT
