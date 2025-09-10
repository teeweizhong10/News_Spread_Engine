# Credit Spread Finder

Finds options trades that work 75% of the time.

## Quick Start

1. Install: `pip install openai tastytrade pandas scipy`
2. Add your OpenAI key to `keys.py`
3. Add TastyTrade login to `login.py`
4. Run: `python3 master.py`
5. Check `trade_advice.txt` for what to trade

## What You Get

Trades that look like this:
- TGT $86/$83 Bull Put
- Win rate: 83%
- Return: 15%
- Risk $260 to make $40

## Daily Use

Every morning: `python3 master.py`

Takes 2 minutes. Shows you 3-5 good trades.

## Files

- `master.py` - Runs everything
- `trade_advice.txt` - Which trades to take
- `stocks.py` - Today's picks

## Trading Rules

Take trades with:
- 70%+ win rate
- 15%+ return
- 7-45 days to expiration

Exit when:
- Make 25-50% profit
- Or lose 2x credit

Risk: $100-200 per trade max

## If It Breaks

No trades found? Market sucks, try tomorrow.

GPT picks are dumb? Change "gpt-3.5-turbo" to "gpt-4" in call_gpt.py

## Warning

You can lose money. Only trade what you can lose.

Made by stonkyoloer
