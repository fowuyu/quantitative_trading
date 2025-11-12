"""
# trade_config.py
# Project trading configuration
# NOTE: adjust values to match your account and risk limits.
from datetime import time

# Market identifiers
MARKET_US = "US"
MARKET_HK = "HK"

trade_config = {
    # Account-level limits
    "account": {
        "currency": "USD",
        "total_max_investment": 200000.0,
    },

    # Per-stock limits
    "per_stock": {
        "max_investment_usd": 10000.0,
        "max_investment_hkd": 80000.0,
        "allow_pyramiding": True,
        "max_entries": 4,
    },

    # Exit configuration (percentages)
    "exit": {
        "use_stop_loss": True,
        "stop_loss_pct": 0.06,
        "use_take_profit": True,
        "take_profit_pct": 0.12,
        "use_oco": False,
    },

    # Market specific settings
    "markets": {
        MARKET_US: {
            "timezone": "US/Eastern",
            "regular_hours": [
                (time(9, 30), time(16, 0)),
            ],
            "supports_fractional_shares": True,
            "default_lot_size": 0.0001,
        },
        MARKET_HK: {
            "timezone": "Asia/Hong_Kong",
            "regular_hours": [
                (time(9, 30), time(12, 0)),
                (time(13, 0), time(16, 0)),
            ],
            "supports_fractional_shares": False,
            "default_lot_size": 100,
        },
    },

    # Symbol-specific overrides
    "symbol_overrides": {
        # e.g. "00001.HK": {"lot_size": 1000},
    },

    "order": {
        "min_cash_buffer": 50.0,
    }
}
"""