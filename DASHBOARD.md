# Crypto Paper Lab

**SIMULATION ONLY · No real funds · No exchange credentials**

**Status:** Active (paper)
**Last checked:** 2026-12-29 02:14 UTC
**Last processed candle close:** 2026-12-29 02:00 UTC

| Account | USD |
|---|---:|
| Starting capital | $10,000.00 |
| Equity | **$10,021.61** |
| Net P&L | $21.61 (0.22%) |
| Cash balance | $10,011.52 |
| Reserved margin | $860.89 |
| Fees / estimated funding | $147.95 / $48.19 |

Closed trades: **12** · Win rate: **41.67%** · Maximum drawdown: **5.09%**

## Open positions

| Coin | Side | Entry | Mark | SL | TP | Lev | Unrlzd P&L |
|---|---|---:|---:|---:|---:|---:|---:|
| ETH | LONG | $1,564.27 | $1,571.00 | $1,552.37 | $1,588.07 | 25× | $46.73 |
| BTC | LONG | $49,083.72 | $48,915.00 | $48,701.62 | $49,847.92 | 25× | $-36.65 |

## Market signals (next bar model)

| Market | Price | Regime | Signal | Z-score |
|---|---:|---|---|---:|
| BTC (PF_XBTUSD) | $48,915.00 | Mean reversion | WAIT | 0.63 |
| ETH (PF_ETHUSD) | $1,571.00 | Neutral | WAIT | 0.73 |
| SOL (PF_SOLUSD) | $59.89 | Mean reversion | WAIT | 0.83 |

## Recent closed trades

| Closed (UTC) | Coin | Side | Strategy | Net P&L | Exit |
|---|---|---|---|---:|---|
| 2026-12-28 23:45 UTC | BTC | SHORT | Mean reversion | $-108.82 | Stop |
| 2026-12-28 23:30 UTC | SOL | SHORT | Mean reversion | $-101.62 | Stop |
| 2026-12-28 20:15 UTC | ETH | SHORT | Mean reversion | $-104.33 | Stop |
| 2026-12-28 09:00 UTC | ETH | SHORT | Momentum | $-101.90 | Stop |
| 2026-12-28 07:30 UTC | SOL | SHORT | Momentum | $150.04 | Target |
| 2026-12-28 07:15 UTC | BTC | SHORT | Momentum | $156.23 | Target |
| 2026-12-28 06:45 UTC | ETH | SHORT | Momentum | $156.28 | Target |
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
