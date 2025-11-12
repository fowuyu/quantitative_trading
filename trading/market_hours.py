# market_hours.py
# Provides market open check with timezone handling and regular-hours windows.
from datetime import datetime, time
import pytz
from trading.trade_config import trade_config, MARKET_US, MARKET_HK

def _is_within_period(local_dt, start_time, end_time):
    t = local_dt.time()
    return (t >= start_time) and (t < end_time)

def is_market_open(market, now_utc=None, include_prepost=False):
    """
    Determine whether 'market' is in regular trading hours.
    - market: MARKET_US or MARKET_HK
    - now_utc: timezone-aware UTC datetime (if None uses datetime.utcnow())
    - include_prepost: include pre/post for US when True
    Returns (is_open: bool, reason: str)
    NOTE: does not include exchange holiday calendar checks. For production, integrate
    pandas_market_calendars or exchange API to check holidays and early closes.
    """
    if now_utc is None:
        now_utc = datetime.utcnow().replace(tzinfo=pytz.utc)
    markets = trade_config["markets"]
    if market not in markets:
        return False, f"Unknown market {market}"

    mconf = markets[market]
    tz = pytz.timezone(mconf["timezone"])
    local_dt = now_utc.astimezone(tz)

    # Weekend check
    if local_dt.weekday() >= 5:
        return False, "Weekend"

    # TODO: connect to exchange calendar for holidays and early closes

    for (start_t, end_t) in mconf["regular_hours"]:
        if _is_within_period(local_dt, start_t, end_t):
            return True, "Regular hours"

    if include_prepost and market == MARKET_US:
        pre_start, pre_end = time(4, 0), time(9, 30)
        post_start, post_end = time(16, 0), time(20, 0)
        if _is_within_period(local_dt, pre_start, pre_end) or _is_within_period(local_dt, post_start, post_end):
            return True, "Pre/Post hours"

    return False, "Outside regular hours"