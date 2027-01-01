# Crypto Paper Lab

**SIMULATION ONLY · No real funds · No exchange credentials**

**Status:** Active (paper)
**Last checked:** 2027-01-01 16:22 UTC
**Last processed candle close:** 2027-01-01 16:15 UTC

| Account | USD |
|---|---:|
| Starting capital | $10,000.00 |
| Equity | **$9,008.45** |
| Net P&L | $-991.55 (-9.92%) |
| Cash balance | $9,008.03 |
| Reserved margin | $944.10 |
| Fees / estimated funding | $380.08 / $112.67 |

Closed trades: **33** · Win rate: **27.27%** · Maximum drawdown: **14.88%**

## Open positions

| Coin | Side | Entry | Mark | SL | TP | Lev | Unrlzd P&L |
|---|---|---:|---:|---:|---:|---:|---:|
| SOL | LONG | $60.41 | $60.70 | $60.04 | $61.14 | 25× | $56.19 |
| BTC | SHORT | $48,876.33 | $49,104.00 | $49,161.03 | $48,306.93 | 25× | $-55.77 |

## Market signals (next bar model)

| Market | Price | Regime | Signal | Z-score |
|---|---:|---|---|---:|
| BTC (PF_XBTUSD) | $49,104.00 | Mean reversion | WAIT | -0.61 |
| ETH (PF_ETHUSD) | $1,619.10 | Mean reversion | WAIT | 1.06 |
| SOL (PF_SOLUSD) | $60.70 | Mean reversion | WAIT | 0.12 |

## Recent closed trades

| Closed (UTC) | Coin | Side | Strategy | Net P&L | Exit |
|---|---|---|---|---:|---|
| 2027-01-01 14:45 UTC | ETH | LONG | Momentum | $-91.99 | Stop |
| 2027-01-01 13:00 UTC | SOL | LONG | Momentum | $-89.57 | Stop |
| 2027-01-01 06:45 UTC | ETH | LONG | Mean reversion | $116.13 | Target |
| 2026-12-31 15:45 UTC | ETH | LONG | Mean reversion | $-87.62 | Stop |
| 2026-12-31 15:00 UTC | SOL | LONG | Momentum | $-91.57 | Stop |
| 2026-12-31 15:00 UTC | BTC | LONG | Mean reversion | $-96.41 | Stop |
| 2026-12-31 12:45 UTC | SOL | SHORT | Mean reversion | $-91.69 | Stop |
| 2026-12-31 09:30 UTC | ETH | LONG | Mean reversion | $-92.06 | Stop |
| 2026-12-31 09:30 UTC | SOL | LONG | Momentum | $-100.57 | Stop |
| 2026-12-31 07:15 UTC | ETH | LONG | Momentum | $-94.93 | Stop |
| 2026-12-31 00:45 UTC | ETH | LONG | Momentum | $153.58 | Target |
| 2026-12-31 00:45 UTC | BTC | LONG | Momentum | $155.20 | Target |
| 2026-12-30 15:15 UTC | SOL | LONG | Momentum | $-76.35 | Risk limit |
| 2026-12-30 15:00 UTC | BTC | SHORT | Mean reversion | $-95.35 | Stop |
| 2026-12-30 07:45 UTC | ETH | LONG | Momentum | $-94.46 | Stop |

## Historical strategy check

Generated: 2026-12-27 16:52 UTC. 2100 synchronized 15-minute bars.

| Period | Return | Max DD | Trades | Win rate |
|---|---:|---:|---:|---:|
| Reference segment (2026-12-06 20:45 UTC – 2026-12-20 18:00 UTC) | -9.26% | 18.94% | 89 | 34.83% |
| Later holdout segment (2026-12-20 18:00 UTC – 2026-12-27 16:45 UTC) | -8.31% | 14.52% | 44 | 29.55% |

Prices are completed public Kraken Futures candles. Fills, fees, funding, liquidation and P&L are estimates. GitHub runs can be late; this is a candle-replay simulator, not an always-connected trading engine.
