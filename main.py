from pathlib import Path


CALL = (
    "Tomorrow BTC advances to $96,800 as renewed US spot-ETF inflows force a "
    "breakout through $95,500; the call is invalidated by a sustained hourly "
    "close below $94,700."
)


Path("/output/entry.txt").write_text(CALL, encoding="utf-8")
