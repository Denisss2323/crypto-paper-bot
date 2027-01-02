# Crypto Paper Lab

**SIMULATION ONLY · No real funds · No exchange credentials**

**Status:** Active (paper)
**Last checked:** 2027-01-02 09:53 UTC
**Last processed candle close:** 2027-01-02 09:45 UTC

| Account | USD |
|---|---:|
| Starting capital | $10,000.00 |
| Equity | **$9,292.75** |
| Net P&L | $-707.25 (-7.07%) |
| Cash balance | $9,280.63 |
| Reserved margin | $576.45 |
| Fees / estimated funding | $449.98 / $130.92 |

Closed trades: **40** · Win rate: **32.50%** · Maximum drawdown: **15.19%**

## Open positions

| Coin | Side | Entry | Mark | SL | TP | Lev | Unrlzd P&L |
|---|---|---:|---:|---:|---:|---:|---:|
| SOL | SHORT | $57.83 | $57.48 | $58.68 | $56.13 | 25× | $34.38 |
| ETH | SHORT | $1,519.54 | $1,523.40 | $1,533.15 | $1,492.32 | 25× | $-22.26 |

## Market signals (next bar model)

| Market | Price | Regime | Signal | Z-score |
|---|---:|---|---|---:|
| BTC (PF_XBTUSD) | $46,967.00 | Mean reversion | WAIT | 1.24 |
| ETH (PF_ETHUSD) | $1,523.40 | Neutral | WAIT | -0.11 |
| SOL (PF_SOLUSD) | $57.48 | Mean reversion | WAIT | 0.49 |

## Recent closed trades

| Closed (UTC) | Coin | Side | Strategy | Net P&L | Exit |
|---|---|---|---|---:|---|
| 2027-01-02 00:30 UTC | BTC | SHORT | Momentum | $145.75 | Target |
| 2027-01-02 00:15 UTC | ETH | SHORT | Momentum | $141.66 | Target |
| 2027-01-01 21:30 UTC | SOL | LONG | Mean reversion | $-87.52 | Stop |
| 2027-01-01 21:30 UTC | BTC | LONG | Mean reversion | $-86.55 | Stop |
| 2027-01-01 20:45 UTC | ETH | SHORT | Mean reversion | $124.89 | Target |
| 2027-01-01 17:15 UTC | SOL | LONG | Mean reversion | $122.78 | Target |
| 2027-01-01 16:30 UTC | BTC | SHORT | Momentum | $-87.16 | Stop |
| 2027-01-01 14:45 UTC | ETH | LONG | Momentum | $-91.99 | Stop |
| 2027-01-01 13:00 UTC | SOL | LONG | Momentum | $-89.57 | Stop |
| 2027-01-01 06:45 UTC | ETH | LONG | Mean reversion | $116.13 | Target |
| 2026-12-31 15:45 UTC | ETH | LONG | Mean reversion | $-87.62 | Stop |
| 2026-12-31 15:00 UTC | SOL | LONG | Momentum | $-91.57 | Stop |
| 2026-12-31 15:00 UTC | BTC | LONG | Mean reversion | $-96.41 | Stop |
| 2026-12-31 12:45 UTC | SOL | SHORT | Mean reversion | $-91.69 | Stop |
| 2026-12-31 09:30 UTC | ETH | LONG | Mean reversion | $-92.06 | Stop |

## Historical strategy check

Generated: 2026-12-27 16:52 UTC. 2100 synchronized 15-minute bars.

| Period | Return | Max DD | Trades | Win rate |
|---|---:|---:|---:|---:|
| Reference segment (2026-12-06 20:45 UTC – 2026-12-20 18:00 UTC) | -9.26% | 18.94% | 89 | 34.83% |
| Later holdout segment (2026-12-20 18:00 UTC – 2026-12-27 16:45 UTC) | -8.31% | 14.52% | 44 | 29.55% |

Prices are completed public Kraken Futures candles. Fills, fees, funding, liquidation and P&L are estimates. GitHub runs can be late; this is a candle-replay simulator, not an always-connected trading engine.
