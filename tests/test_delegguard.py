"""Tests for delegguard."""
from delegguard import analyze


def test_finds_active_delegation():
    accounts = [
        {"pubkey": "ta1", "mint": "USDC", "delegate": "DApp1", "delegatedAmount": "1000"},
        {"pubkey": "ta2", "mint": "BONK", "delegate": None, "delegatedAmount": "0"},
    ]
    rep = analyze(accounts)
    assert len(rep.delegations) == 1
    assert rep.delegations[0].delegate == "DApp1"
    assert rep.delegations[0].amount == 1000


def test_zero_amount_not_flagged():
    rep = analyze([{"pubkey": "x", "mint": "m", "delegate": "D", "delegatedAmount": "0"}])
    assert rep.delegations == []


def test_no_delegate_clean():
    rep = analyze([{"pubkey": "x", "mint": "m", "delegate": None, "delegatedAmount": "0"}])
    assert rep.delegations == []
    assert rep.total_accounts == 1
