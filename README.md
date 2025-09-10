# Credit Spread Analysis Pipeline

Professional-grade automated system for finding and trading credit spreads using GPT + TastyTrade.

## Features

- **GPT-4 Stock Selection**: Identifies 22 stocks with catalysts across all SPDR sectors
- **Real Market Data**: Live prices, options chains, and Greeks from TastyTrade
- **Professional Calculations**: Black-Scholes probability, real bid/ask spreads, actual ROI
- **Automated Analysis**: Finds optimal bull put and bear call spreads
- **Trade Advisor**: GPT analyzes spreads and provides entry/exit strategies

## Quality Metrics

- **Probability of Profit**: 74-83% using real implied volatility
- **ROI**: 12-19% based on actual bid/ask prices  
- **Delta**: -0.20 to -0.25 short strikes
- **DTE**: 7-45 days optimal range
- **Distance**: 5-7% from current price

## Installation

```bash
pip install openai tastytrade pandas scipy
