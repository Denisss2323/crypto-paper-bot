# Crypto Paper Lab

**SIMULATION ONLY · No real funds · No exchange credentials**

**Status:** Active (paper)
**Last checked:** 2026-12-28 01:07 UTC
**Last processed candle close:** 2026-12-28 01:00 UTC

| Account | USD |
|---|---:|
| Starting capital | $10,000.00 |
| Equity | **$9,927.85** |
| Net P&L | $-72.15 (-0.72%) |
| Cash balance | $9,970.99 |
| Reserved margin | $649.37 |
| Fees / estimated funding | $68.87 / $11.98 |

Closed trades: **5** · Win rate: **40.00%** · Maximum drawdown: **3.68%**

## Open positions

| Coin | Side | Entry | Mark | SL | TP | Lev | Unrlzd P&L |
|---|---|---:|---:|---:|---:|---:|---:|
| BTC | SHORT | $49,021.29 | $49,177.00 | $49,544.59 | $47,974.69 | 25× | $-25.62 |
| ETH | SHORT | $1,571.73 | $1,575.10 | $1,588.24 | $1,538.71 | 25× | $-17.53 |

## Market signals (next bar model)

| Market | Price | Regime | Signal | Z-score |
|---|---:|---|---|---:|
| BTC (PF_XBTUSD) | $49,177.00 | Neutral | WAIT | -0.93 |
| ETH (PF_ETHUSD) | $1,575.10 | Momentum | WAIT | -0.88 |
| SOL (PF_SOLUSD) | $59.77 | Momentum | WAIT | -0.73 |

## Recent closed trades

| Closed (UTC) | Coin | Side | Strategy | Net P&L | Exit |
|---|---|---|---|---:|---|
| 2026-12-27 23:30 UTC | ETH | LONG | Mean reversion | $-97.81 | Stop |
| 2026-12-27 23:15 UTC | BTC | LONG | Mean reversion | $-97.56 | Stop |
| 2026-12-27 22:45 UTC | SOL | LONG | Mean reversion | $-98.89 | Stop |
| 2026-12-27 21:30 UTC | BTC | SHORT | Mean reversion | $131.85 | Target |
| 2026-12-27 21:15 UTC | ETH | SHORT | Mean reversion | $142.32 | Target |

## Historical strategy check

Generated: 2026-12-27 16:52 UTC. 2100 synchronized 15-minute bars.

| Period | Return | Max DD | Trades | Win rate |
|---|---:|---:|---:|---:|
| Reference segment (2026-12-06 20:45 UTC – 2026-12-20 18:00 UTC) | -9.26% | 18.94% | 89 | 34.83% |
| Later holdout segment (2026-12-20 18:00 UTC – 2026-12-27 16:45 UTC) | -8.31% | 14.52% | 44 | 29.55% |

Prices are completed public Kraken Futures candles. Fills, fees, funding, liquidation and P&L are estimates. GitHub runs can be late; this is a candle-replay simulator, not an always-connected trading engine.
