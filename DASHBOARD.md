# Crypto Paper Lab

**SIMULATION ONLY · No real funds · No exchange credentials**

**Status:** Active (paper)
**Last checked:** 2026-12-31 11:55 UTC
**Last processed candle close:** 2026-12-31 11:45 UTC

| Account | USD |
|---|---:|
| Starting capital | $10,000.00 |
| Equity | **$9,527.63** |
| Net P&L | $-472.37 (-4.72%) |
| Cash balance | $9,446.65 |
| Reserved margin | $504.12 |
| Fees / estimated funding | $290.97 / $88.01 |

Closed trades: **26** · Win rate: **30.77%** · Maximum drawdown: **10.78%**

## Open positions

| Coin | Side | Entry | Mark | SL | TP | Lev | Unrlzd P&L |
|---|---|---:|---:|---:|---:|---:|---:|
| BTC | LONG | $50,704.21 | $51,030.00 | $50,409.98 | $51,292.66 | 25× | $80.98 |

## Market signals (next bar model)

| Market | Price | Regime | Signal | Z-score |
|---|---:|---|---|---:|
| BTC (PF_XBTUSD) | $51,030.00 | Mean reversion | WAIT | 0.51 |
| ETH (PF_ETHUSD) | $1,640.10 | Mean reversion | WAIT | 0.67 |
| SOL (PF_SOLUSD) | $61.28 | Mean reversion | SHORT | 1.96 |

## Recent closed trades

| Closed (UTC) | Coin | Side | Strategy | Net P&L | Exit |
|---|---|---|---|---:|---|
| 2026-12-31 09:30 UTC | ETH | LONG | Mean reversion | $-92.06 | Stop |
| 2026-12-31 09:30 UTC | SOL | LONG | Momentum | $-100.57 | Stop |
| 2026-12-31 07:15 UTC | ETH | LONG | Momentum | $-94.93 | Stop |
| 2026-12-31 00:45 UTC | ETH | LONG | Momentum | $153.58 | Target |
| 2026-12-31 00:45 UTC | BTC | LONG | Momentum | $155.20 | Target |
| 2026-12-30 15:15 UTC | SOL | LONG | Momentum | $-76.35 | Risk limit |
| 2026-12-30 15:00 UTC | BTC | SHORT | Mean reversion | $-95.35 | Stop |
| 2026-12-30 07:45 UTC | ETH | LONG | Momentum | $-94.46 | Stop |
| 2026-12-30 05:30 UTC | SOL | SHORT | Mean reversion | $-93.36 | Stop |
| 2026-12-30 05:30 UTC | BTC | LONG | Mean reversion | $130.98 | Target |
| 2026-12-30 05:15 UTC | ETH | SHORT | Mean reversion | $-94.83 | Stop |
| 2026-12-29 07:45 UTC | ETH | LONG | Momentum | $-70.10 | Risk limit |
| 2026-12-29 07:15 UTC | SOL | LONG | Momentum | $-99.90 | Stop |
| 2026-12-29 02:15 UTC | BTC | LONG | Momentum | $-97.85 | Stop |
| 2026-12-28 23:45 UTC | BTC | SHORT | Mean reversion | $-108.82 | Stop |

## Historical strategy check

Generated: 2026-12-27 16:52 UTC. 2100 synchronized 15-minute bars.

| Period | Return | Max DD | Trades | Win rate |
|---|---:|---:|---:|---:|
| Reference segment (2026-12-06 20:45 UTC – 2026-12-20 18:00 UTC) | -9.26% | 18.94% | 89 | 34.83% |
| Later holdout segment (2026-12-20 18:00 UTC – 2026-12-27 16:45 UTC) | -8.31% | 14.52% | 44 | 29.55% |

Prices are completed public Kraken Futures candles. Fills, fees, funding, liquidation and P&L are estimates. GitHub runs can be late; this is a candle-replay simulator, not an always-connected trading engine.
