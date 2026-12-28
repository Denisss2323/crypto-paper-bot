# Crypto Paper Lab

**SIMULATION ONLY · No real funds · No exchange credentials**

**Status:** Active (paper)
**Last checked:** 2026-12-28 08:06 UTC
**Last processed candle close:** 2026-12-28 08:00 UTC

| Account | USD |
|---|---:|
| Starting capital | $10,000.00 |
| Equity | **$10,390.44** |
| Net P&L | $390.44 (3.90%) |
| Cash balance | $10,437.50 |
| Reserved margin | $379.12 |
| Fees / estimated funding | $93.05 / $22.74 |

Closed trades: **8** · Win rate: **62.50%** · Maximum drawdown: **3.68%**

## Open positions

| Coin | Side | Entry | Mark | SL | TP | Lev | Unrlzd P&L |
|---|---|---:|---:|---:|---:|---:|---:|
| ETH | SHORT | $1,521.84 | $1,529.40 | $1,536.02 | $1,493.48 | 25× | $-47.06 |

## Market signals (next bar model)

| Market | Price | Regime | Signal | Z-score |
|---|---:|---|---|---:|
| BTC (PF_XBTUSD) | $47,950.00 | Momentum | WAIT | -1.45 |
| ETH (PF_ETHUSD) | $1,529.40 | Momentum | WAIT | -1.87 |
| SOL (PF_SOLUSD) | $58.45 | Momentum | WAIT | -1.44 |

## Recent closed trades

| Closed (UTC) | Coin | Side | Strategy | Net P&L | Exit |
|---|---|---|---|---:|---|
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
