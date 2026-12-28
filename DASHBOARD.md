# Crypto Paper Lab

**SIMULATION ONLY · No real funds · No exchange credentials**

**Status:** Active (paper)
**Last checked:** 2026-12-28 18:59 UTC
**Last processed candle close:** 2026-12-28 18:45 UTC

| Account | USD |
|---|---:|
| Starting capital | $10,000.00 |
| Equity | **$10,418.77** |
| Net P&L | $418.77 (4.19%) |
| Cash balance | $10,319.46 |
| Reserved margin | $1,025.22 |
| Fees / estimated funding | $110.65 / $31.99 |

Closed trades: **9** · Win rate: **55.56%** · Maximum drawdown: **3.68%**

## Open positions

| Coin | Side | Entry | Mark | SL | TP | Lev | Unrlzd P&L |
|---|---|---:|---:|---:|---:|---:|---:|
| BTC | SHORT | $48,762.37 | $48,488.00 | $49,077.14 | $48,132.82 | 25× | $71.34 |
| ETH | SHORT | $1,545.04 | $1,541.70 | $1,554.73 | $1,525.64 | 25× | $27.97 |

## Market signals (next bar model)

| Market | Price | Regime | Signal | Z-score |
|---|---:|---|---|---:|
| BTC (PF_XBTUSD) | $48,488.00 | Mean reversion | WAIT | -0.29 |
| ETH (PF_ETHUSD) | $1,541.70 | Mean reversion | WAIT | 0.24 |
| SOL (PF_SOLUSD) | $59.05 | Mean reversion | WAIT | 0.45 |

## Recent closed trades

| Closed (UTC) | Coin | Side | Strategy | Net P&L | Exit |
|---|---|---|---|---:|---|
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
