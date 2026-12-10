import json
from pathlib import Path

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)
from providers.bloomberg_provider import fetch_bloomberg_prices

# Robust resolution of instruments.json
CANDIDATE_DATA_DIRS = [
    Path("data/sample"),
    Path("../data/sample"),
    Path("../../data/sample"),
]

LOOKBACK_LABEL = "1 month"
INTERVAL_LABEL = "Daily"
PROVIDER_LABEL = "Bloomberg stage - APPROVED_SAMPLE"


def get_instruments_file():
    for d in CANDIDATE_DATA_DIRS:
        candidate = d / "instruments.json"
        if candidate.exists():
            return candidate
    return CANDIDATE_DATA_DIRS[0] / "instruments.json"


def load_instruments():
    """Load instrument and benchmark metadata from JSON."""
    with open(get_instruments_file(), encoding="utf-8") as file:
        return json.load(file)


def build_market_snapshot(provider_mode="APPROVED_SAMPLE"):
    """
    Construct the unified market snapshot for MarketPulse.
    This application result is consumed identically by the terminal CLI
    and the interactive Dash dashboard.
    """
    instruments = load_instruments()
    instrument = instruments["instrument"]
    benchmark = instruments["benchmark"]

    # Acquisition via Bloomberg provider (APPROVED_SAMPLE by default)
    raw_instrument_prices = fetch_bloomberg_prices(instrument["ticker"], mode=provider_mode)
    raw_benchmark_prices = fetch_bloomberg_prices(benchmark["ticker"], mode=provider_mode)

    # Align series on common dates
    aligned_instrument, aligned_benchmark = align_series(
        raw_instrument_prices,
        raw_benchmark_prices,
    )

    # Compute quantitative metrics via analytics.py
    instrument_return = calculate_period_return(aligned_instrument)
    benchmark_return = calculate_period_return(aligned_benchmark)
    relative_perf = calculate_relative_performance(instrument_return, benchmark_return)
    instrument_base_100 = calculate_base_100(aligned_instrument)
    benchmark_base_100 = calculate_base_100(aligned_benchmark)

    provider_name = PROVIDER_LABEL if provider_mode == "APPROVED_SAMPLE" else "Bloomberg - LIVE"

    return {
        "provider": provider_name,
        "lookback": LOOKBACK_LABEL,
        "interval": INTERVAL_LABEL,
        "instrument": {
            "ticker": instrument["ticker"],
            "name": instrument["name"],
            "currency": instrument.get("currency", "USD"),
        },
        "benchmark": {
            "ticker": benchmark["ticker"],
            "name": benchmark["name"],
        },
        "instrument_return": instrument_return,
        "benchmark_return": benchmark_return,
        "relative_performance": relative_perf,
        "instrument_base_100": instrument_base_100,
        "benchmark_base_100": benchmark_base_100,
    }


def print_market_snapshot(snapshot):
    """Render market snapshot as clean, structured console output."""
    inst = snapshot["instrument"]
    bm = snapshot["benchmark"]

    print("=== MarketPulse ===")
    print()
    print("Market configuration")
    print(f"Provider : {snapshot['provider']}")
    print(f"Period   : {snapshot['lookback']}")
    print(f"Interval : {snapshot['interval']}")
    print()
    print("Instrument")
    print(f"{inst['ticker']} - {inst['name']}")
    print(f"Observations : {len(snapshot['instrument_base_100'])}")
    print(f"Period return: {snapshot['instrument_return']:+.2f}%")
    print()
    print("Benchmark")
    print(f"{bm['ticker']} - {bm['name']}")
    print(f"Observations : {len(snapshot['benchmark_base_100'])}")
    print(f"Period return: {snapshot['benchmark_return']:+.2f}%")
    print()
    print("Performance comparison")
    print(f"Relative performance: {snapshot['relative_performance']:+.2f} percentage points")


def main():
    snapshot = build_market_snapshot()
    print_market_snapshot(snapshot)


if __name__ == "__main__":
    main()
