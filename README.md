# Crypto Paper Lab

**Paper money only** · $10,000 virtual capital · BTC / ETH / SOL · Up to 25× simulated leverage.

## Open on iPhone

- [Account dashboard](DASHBOARD.md) — balance, open trades, signals, performance, and data status.
- [Run now / recent runs](https://github.com/Denisss2323/crypto-paper-bot/actions/workflows/paper-bot.yml) — if needed, tap **Run workflow**. Scheduled every 15 minutes, subject to GitHub availability.
- [Settings](config.json) — change simulated parameters; use enabled=false to prevent new entries and close existing paper positions at the next processed bar. To stop scheduled execution, disable the workflow in Actions.
- The repo is public by request; the dashboard, simulated trades and code are public. Do not enter real personal data or API keys.

## Research design

This implementation is independently written, informed by the public publisher description and contents of Ernest P. Chan's *Quantitative Trading: How to Build Your Own Algorithmic Trading Business (Revised Edition)*. The complete purchased Apple Books text was not accessible from its public listing. This is **not a reproduction of the book's code or a claim that its exact strategies were implemented**.

The system scans completed 15-minute Kraken Futures trade candles:
1. Momentum regime: 24-bar efficiency ratio ≥ 0.30; long/short on a 20-bar closing breakout aligned with 20/80 exponential averages.
2. Mean-reversion regime: efficiency ratio ≤ 0.25; take the opposite direction when the 20-bar close z-score reaches ±1.8. Neutral between regimes.
3. Next bar-open simulation: adverse slippage, volatility-based stop (2 ATR momentum, 1.5 ATR mean reversion), 2R target, 24-hour time exit, four-bar re-entry cooldown.
4. Risk budget: 1% equity by default, maximum two simultaneous positions, 70% total margin cap, leverage dynamically chosen between 1 and 25× with an estimated liquidation level beyond the stop. Pause entries and flatten simulated positions when a 3% UTC day loss or 20% drawdown limit is reached. These are modeled guardrails, not guaranteed maximum losses.
5. The backtest uses fixed parameters, two chronological independent blocks (reference and later holdout), no look-ahead, and the same costs and execution rules. It is not a strategy optimization or evidence of future profitability.

## Simulation assumptions / limitations

- The bot only downloads public candles and writes local simulated transactions; there is no exchange-account integration or real order code.
- Paper runs replay completed 15-minute candles after activation. All entries use the next bar open, and stop/target exits use simulated OHLC touches; snapshots may lag by the duration of a bar plus Actions delays. The first run skips the in-progress bar so it cannot invent pre-activation trades. When scheduled runs are delayed, missing bars are replayed in order, not represented as actual live fills.
- Fee 0.05% per side, 0.03% slippage per side, and conservative estimated funding charge 0.01% per hour regardless of direction. Position sizing budgets four hours of estimated funding; longer holds can exceed the planned cost budget; these are configurable assumptions, not verified account fees or actual funding rates.
- If stop and target touch in one bar, stop is assumed first. Gaps use adverse opening prices, and loss is limited to simplified isolated position margin before costs. Mark-price liquidation, exchange-specific maintenance tiers, market depth, real funding, order queue, and exchange downtime are not fully modeled.
- Strict market data gap checks prevent state advancing on stale/missing prices. If a data error appears, check workflow logs; do not silently reset the account.
- Backtests use the currently selected assets and limited history, not survivorship-bias-free data. Prices and fills are modeled and metrics are research-only.
- GitHub Actions does not guarantee 24/7 real-time execution. Delays, outages or platform quotas may affect runs.
- To reset deliberately, disable the workflow and remove state.json and backtest.json using GitHub, then re-enable and manually run. That deletes the current simulated history from the active snapshot (not from Git history).

### Local testing

Python 3.10+ standard library only.

```bash
python -m unittest -v
python bot.py --backtest
```

The first command tests accounting, long and short positions, risk caps, stop/target ambiguity, duplicate bars, no look-ahead and a deterministic synthetic-data backtest. The second requires internet access to Kraken Futures and creates/updates the simulated account state and dashboard.

## Sources

- [Apple Books listing](https://books.apple.com/se/book/quantitative-trading/id6759742400?l=en-GB)
- [Wiley publisher contents](https://www.wiley.com/en-fr/shop/general-finance-investments/quantitative-trading-how-to-build-your-own-algorithmic-trading-business-revised-edition-2nd-edition-p-9781394378043)
- [Kraken public candle API](https://docs.kraken.com/api-reference/candles/market-candles)
- [GitHub schedule limitations](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)
