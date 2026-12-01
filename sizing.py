import math


def position_size(signal: float, vol: float, target_vol: float = 0.02, cap: int = 1000) -> int:
    """Shares to hold for a signal in [-1, 1] at today's volatility.

    Full size (cap shares) when vol equals target_vol, smaller when vol is higher,
    never larger than cap when vol is lower; the signal is clipped to [-1, 1];
    zero or negative vol means stay flat. Truncate to an int.
    """
    # Flat on bad inputs: vol <= 0, or NaN/inf in either argument
    if not (math.isfinite(signal) and math.isfinite(vol) and vol > 0):
        return 0
    s = max(-1.0, min(1.0, signal))       # clip signal to [-1, 1]
    scale = min(1.0, target_vol / vol)    # shrink when vol > target, never lever up
    return int(s * scale * cap)           # int() truncates toward zero
