"""delegguard — find active SPL token delegations (drain risk)."""
from __future__ import annotations

from .core import Delegation, Report, analyze, fetch_token_accounts

__version__ = "0.1.0"
__all__ = ["analyze", "fetch_token_accounts", "Delegation", "Report"]
