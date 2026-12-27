"""Public market data only. Deterministic candle-based paper execution; NO orders."""
from __future__ import annotations
import argparse
from dataclasses import dataclass
from datetime import datetime, timezone
import json
import math
from pathlib import Path
import statistics as stats
import time
from urllib.request import Request, urlopen
from urllib.parse import urlencode

ROOT = Path(__file__).resolve().parent
BAR = 900
WARM = 100
COINS = {"BTC": ("PF_XBTUSD", "PF_BTCUSD"), "ETH": ("PF_ETHUSD",), "SOL": ("PF_SOLUSD",)}
URL = "https://futures.kraken.com/api/charts/v1/trade/"
VERSION = 1

@dataclass(frozen=True)
class Candle:
    t: int
    o: float
    h: float
    l: float
    c: float
    v: float = 0

def utc(t):
    return datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

def day(t):
    return datetime.fromtimestamp(t, timezone.utc).date().isoformat()

def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))

def write_json(path, data):
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    tmp.replace(path)

def config():
    c = read_json(ROOT / "config.json")
    limits = {"starting_balance": (1, 100000000), "max_leverage": (1, 25), "risk_per_trade": (0.0001, .10),
              "daily_loss_limit": (.001, .5), "max_drawdown": (.01, .9), "max_positions": (1, len(COINS)),
              "max_margin_fraction": (.01, .95), "taker_fee": (0, .02), "slippage": (0, .02),
              "funding_cost_per_hour": (0, .02), "maintenance_margin": (.001, .03), "max_cost_to_stop": (.01, 1)}
    for k, (lo, hi) in limits.items():
        v = c.get(k)
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or not lo <= v <= hi:
            raise ValueError(f"Invalid config: {k}")
    if not isinstance(c["max_positions"], int) or not isinstance(c["max_leverage"], int):
        raise ValueError("Leverage and max_positions must be integers.")
    if not isinstance(c.get("enabled"), bool):
        raise ValueError("enabled must be true or false")
    return c

def get(url):
    error = None
    for attempt in range(3):
        try:
            req = Request(url, headers={"User-Agent": "CryptoPaperLab/1.0", "Accept": "application/json"})
            with urlopen(req, timeout=15) as result:
                return json.load(result)
        except Exception as exc:
            error = exc
            if attempt < 2:
                time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"Public market request failed: {error}")

def parse_candles(rows, end):
    out = {}
    for x in rows:
        try:
            t = int(x["time"])
            if t > 10**12:
                t //= 1000
            c = Candle(t, float(x["open"]), float(x["high"]), float(x["low"]), float(x["close"]), float(x.get("volume", 0)))
        except (ValueError, KeyError, TypeError) as exc:
            raise ValueError("Malformed candle data") from exc
        if t % BAR or not all(math.isfinite(v) for v in (c.o, c.h, c.l, c.c, c.v)) or min(c.o, c.h, c.l, c.c) <= 0 or c.v < 0 or not c.l <= min(c.o, c.c) <= max(c.o, c.c) <= c.h:
            raise ValueError("Invalid OHLC candle")
        if t + BAR <= end:
            out[t] = c
    return out

def load_market(now, count):
    end = now // BAR * BAR
    start = end - count * BAR
    markets, names = {}, {}
    for coin, symbols in COINS.items():
        last_error = None
        for symbol in symbols:
            try:
                rows = {}
                for lo in range(start, end, 350 * BAR):
                    hi = min(lo + 350 * BAR, end)
                    query = urlencode({"from": lo, "to": hi, "count": 351})
                    payload = get(URL + symbol + "/15m?" + query)
                    if not isinstance(payload.get("candles"), list) or not payload["candles"]:
                        raise ValueError(f"No public candles returned for {symbol}")
                    rows.update(parse_candles(payload["candles"], end))
                if end - BAR not in rows:
                    raise ValueError(f"Most recent completed candle missing for {symbol}")
                markets[coin] = rows
                names[coin] = symbol
                break
            except Exception as exc:
                last_error = exc
        else:
            raise RuntimeError(f"{coin}: {last_error}")
    # Only use a common uninterrupted suffix. Never invent or forward-fill missing bars.
    common = set.intersection(*(set(m.keys()) for m in markets.values()))
    times = []
    t = end - BAR
    while t in common and t >= start:
        times.append(t)
        t -= BAR
    times.reverse()
    if len(times) <= WARM + 5:
        raise RuntimeError("Too little continuous data; simulation halted")
    return times, {k: [m[t] for t in times] for k, m in markets.items()}, names

def ema(values, n):
    value = values[0]
    a = 2 / (n + 1)
    for x in values[1:]:
        value += a * (x - value)
    return value

def signal(history):
    """Uses only candles closed before the execution bar opens."""
    if len(history) < WARM:
        return {"side": 0, "regime": "Warm-up", "z": 0, "efficiency": 0, "atr": 0}
    h = history[-WARM:]
    p = [a.c for a in h]
    atr = stats.mean(max(b.h - b.l, abs(b.h - a.c), abs(b.l - a.c)) for a, b in zip(h[-21:-1], h[-20:]))
    recent = p[-24:]
    distance = sum(abs(b-a) for a,b in zip(recent, recent[1:]))
    er = abs(recent[-1] - recent[0]) / distance if distance else 0
    sd = stats.pstdev(p[-20:])
    z = (p[-1] - stats.mean(p[-20:])) / sd if sd else 0
    fast, slow = ema(p, 20), ema(p, 80)
    side, regime = 0, "Neutral"
    if er >= .30:
        regime = "Momentum"
        if p[-1] > max(p[-21:-1]) and fast > slow:
            side = 1
        elif p[-1] < min(p[-21:-1]) and fast < slow:
            side = -1
    elif er <= .25:
        regime = "Mean reversion"
        if z <= -1.8:
            side = 1
        elif z >= 1.8:
            side = -1
    return {"side": side, "regime": regime, "z": z, "efficiency": er, "atr": atr,
            "distance": atr * (2 if regime == "Momentum" else 1.5)}

def new_state(c, cursor=None):
    balance = float(c["starting_balance"])
    return {"version": VERSION, "starting_balance": balance, "cash": balance, "positions": {}, "closed": [],
            "cursor": cursor, "peak": balance, "max_dd": 0., "day": None, "daily_start": balance, "day_halt": False,
            "halt": False, "last_exit": {}, "equity_curve": [], "signals": {}, "marks": {}, "fees": 0.,
            "funding": 0., "trades": 0, "wins": 0, "gross_wins": 0., "gross_losses": 0.}

def unrealized(p, price):
    return p["side"] * p["qty"] * (price - p["entry"])

def equity(s, marks):
    return s["cash"] + sum(unrealized(p, marks.get(k, p["entry"])) for k,p in s["positions"].items())

def risk_stop(s, c, marks, t):
    e = equity(s, marks)
    if s["day"] != day(t):
        s["day"], s["daily_start"], s["day_halt"] = day(t), e, False
    s["peak"] = max(s["peak"], e)
    dd = max(0., 1 - e / s["peak"]) if s["peak"] > 0 else 1.
    s["max_dd"] = max(s["max_dd"], dd)
    if dd >= c["max_drawdown"] or e <= 0:
        s["halt"] = True
    if e <= s["daily_start"] * (1 - c["daily_loss_limit"]):
        s["day_halt"] = True

def entry(s, c, coin, sig, price, marks, t):
    if not c["enabled"] or s["halt"] or s["day_halt"] or coin in s["positions"] or not sig["side"] or len(s["positions"]) >= c["max_positions"]:
        return
    if t - s["last_exit"].get(coin, -10**12) < 4 * BAR:
        return
    e = equity(s, marks)
    if e <= 0:
        return
    side = sig["side"]
    fill = price * (1 + side * c["slippage"])
    distance = max(sig["distance"], fill * .001)
    cost = fill * (2 * c["taker_fee"] + c["slippage"] + 4 * c["funding_cost_per_hour"])
    if cost / distance > c["max_cost_to_stop"]:
        return
    lever = min(c["max_leverage"], int(1 / (2 * distance / fill + c["maintenance_margin"] + 2*c["taker_fee"])))
    if lever < 1:
        return
    margin_used = sum(p["margin"] for p in s["positions"].values())
    capacity = max(0., min(e*c["max_margin_fraction"], s["cash"]) - margin_used)
    qty = min(e*c["risk_per_trade"]/(distance+cost), capacity/(fill/lever + fill*c["taker_fee"]))
    if qty * fill < 20:
        return
    fee = qty*fill*c["taker_fee"]
    margin = qty*fill/lever
    liq_distance = fill * (1/lever - c["maintenance_margin"])
    if liq_distance <= distance:
        return
    s["cash"] -= fee
    s["fees"] += fee
    s["positions"][coin] = {"side": side, "entry": fill, "qty": qty, "margin": margin, "leverage": lever,
                             "stop": fill-side*distance, "target": fill+side*2*distance,
                             "liquidation": max(0., fill-side*liq_distance), "opened": t,
                             "strategy": sig["regime"], "entry_fee": fee, "funding": 0.}

def close(s, c, coin, raw, t, reason):
    p = s["positions"].pop(coin)
    price = raw * (1-p["side"]*c["slippage"])
    gross = max(-p["margin"], unrealized(p, price))  # simplified isolated collateral loss
    fee = p["qty"]*price*c["taker_fee"]
    net = gross - fee - p["entry_fee"] - p["funding"]
    s["cash"] += gross-fee
    s["fees"] += fee
    record = dict(p, coin=coin, exit=price, closed_at=t, reason=reason, pnl=net)
    s["closed"].append(record)
    s["trades"] += 1
    s["wins"] += int(net > 0)
    s["gross_wins"] += max(0., net)
    s["gross_losses"] += max(0., -net)
    s["last_exit"][coin] = t

def exit_price(p, b, opening_only=False):
    """Adverse opening gaps; pessimistic stop-first if both levels touch."""
    side = p["side"]
    if (b.o-p["liquidation"])*side <= 0:
        return b.o, "Estimated liquidation"
    if (b.o-p["stop"])*side <= 0:
        return b.o, "Stop gap"
    if (b.o-p["target"])*side >= 0:
        return p["target"], "Target"
    if opening_only:
        return None
    adverse = b.l if side == 1 else b.h
    favorable = b.h if side == 1 else b.l
    if (adverse-p["stop"])*side <= 0:
        return p["stop"], "Stop"
    if (favorable-p["target"])*side >= 0:
        return p["target"], "Target"
    return None

def step(s, c, data, i):
    bars = {k: v[i] for k,v in data.items()}
    t = next(iter(bars.values())).t
    if s["cursor"] is not None and t <= s["cursor"]:
        return
    opening = {k:b.o for k,b in bars.items()}
    # Existing positions are handled at open before creating new ones.
    risk_stop(s,c,opening,t)
    for coin,p in list(s["positions"].items()):
        event = exit_price(p,bars[coin],True)
        if event:
            close(s,c,coin,event[0],t,event[1])
        elif t-p["opened"] >= 86400 or not c["enabled"] or s["halt"] or s["day_halt"]:
            close(s,c,coin,bars[coin].o,t,"Time exit" if t-p["opened"] >= 86400 else "Risk/pause exit")
    risk_stop(s,c,opening,t)
    sigs = {k:signal(v[max(0,i-WARM):i]) for k,v in data.items()}
    for coin in COINS:
        entry(s,c,coin,sigs[coin],bars[coin].o,opening,t)
    for coin,p in list(s["positions"].items()):
        # Deliberately conservative symmetric estimated funding cost per held bar.
        funding = p["qty"]*bars[coin].o*c["funding_cost_per_hour"]*BAR/3600
        s["cash"] -= funding
        s["funding"] += funding
        p["funding"] += funding
        event = exit_price(p,bars[coin])
        if event:
            close(s,c,coin,event[0],t+BAR,event[1])
    marks = {k:b.c for k,b in bars.items()}
    risk_stop(s,c,marks,t)
    if s["halt"] or s["day_halt"]:
        for coin in list(s["positions"]):
            close(s,c,coin,marks[coin],t+BAR,"Risk limit")
        risk_stop(s,c,marks,t)
    s["cursor"], s["marks"] = t, marks
    s["signals"] = {k:signal(v[max(0,i-WARM+1):i+1]) for k,v in data.items()}
    s["equity_curve"].append([t+BAR,equity(s,marks)])
    s["equity_curve"] = s["equity_curve"][-400:]

def metrics(s):
    e = equity(s,s["marks"])
    return {"equity": e, "return_pct": 100*(e/s["starting_balance"]-1), "max_drawdown_pct": 100*s["max_dd"],
            "closed_trades": s["trades"], "win_rate": 100*s["wins"]/s["trades"] if s["trades"] else None,
            "profit_factor": s["gross_wins"]/s["gross_losses"] if s["gross_losses"] else None,
            "fees": s["fees"], "estimated_funding": s["funding"]}

def backtest(c, times, data):
    # Fixed hyperparameters, separate later block; no optimization on either block.
    split = WARM + (len(times)-WARM)*2//3
    reports = []
    for label, lo, hi in (("Reference segment",WARM,split),("Later holdout segment",split,len(times))):
        s = new_state(c)
        for i in range(lo,hi):
            step(s,c,data,i)
        reports.append(dict(metrics(s), label=label, start=utc(times[lo]), end=utc(times[hi-1]+BAR),
                            open_positions=len(s["positions"])))
    return {"generated_at": utc(int(time.time())), "bars": len(times), "segments": reports,
            "note": "Historical simulation; fixed parameters, independent $10k starts, open positions marked at end. Not a forecast."}

def money(x):
    return f"${x:,.2f}"

def pct(x):
    return "—" if x is None else f"{x:.2f}%"

def report(s, bt, status, now, names):
    m = metrics(s)
    lines = ["# Crypto Paper Lab", "", "**SIMULATION ONLY · No real funds · No exchange credentials**", "",
             f"**Status:** {status}", f"**Last checked:** {utc(now)}",
             f"**Last processed candle close:** {utc(s['equity_curve'][-1][0]) if s['equity_curve'] else 'Not yet — waiting for first full candle after activation'}",
             "", "| Account | USD |","|---|---:|",
             f"| Starting capital | {money(s['starting_balance'])} |",
             f"| Equity | **{money(m['equity'])}** |", f"| Net P&L | {money(m['equity']-s['starting_balance'])} ({pct(m['return_pct'])}) |",
             f"| Cash balance | {money(s['cash'])} |", f"| Reserved margin | {money(sum(p['margin'] for p in s['positions'].values()))} |",
             f"| Fees / estimated funding | {money(s['fees'])} / {money(s['funding'])} |", "",
             f"Closed trades: **{s['trades']}** · Win rate: **{pct(m['win_rate'])}** · Maximum drawdown: **{pct(m['max_drawdown_pct'])}**",
             "", "## Open positions", "", "| Coin | Side | Entry | Mark | SL | TP | Lev | Unrlzd P&L |","|---|---|---:|---:|---:|---:|---:|---:|"]
    for k,p in s["positions"].items():
        mark=s["marks"].get(k,p["entry"])
        lines.append(f"| {k} | {'LONG' if p['side']==1 else 'SHORT'} | {money(p['entry'])} | {money(mark)} | {money(p['stop'])} | {money(p['target'])} | {p['leverage']}× | {money(unrealized(p,mark))} |")
    if not s["positions"]:
        lines += ["| — | No open positions | — | — | — | — | — | — |"]
    lines += ["","## Market signals (next bar model)","","| Market | Price | Regime | Signal | Z-score |","|---|---:|---|---|---:|"]
    for k,sig in s["signals"].items():
        lines.append(f"| {k} ({names.get(k,'—')}) | {money(s['marks'][k])} | {sig['regime']} | { {1:'LONG',-1:'SHORT',0:'WAIT'}[sig['side']] } | {sig['z']:.2f} |")
    lines += ["","## Recent closed trades","","| Closed (UTC) | Coin | Side | Strategy | Net P&L | Exit |","|---|---|---|---|---:|---|"]
    for p in reversed(s["closed"][-15:]):
        lines.append(f"| {utc(p['closed_at'])} | {p['coin']} | {'LONG' if p['side']==1 else 'SHORT'} | {p['strategy']} | {money(p['pnl'])} | {p['reason']} |")
    if not s["closed"]:
        lines.append("| — | — | — | — | — | No closed trades yet |")
    lines += ["","## Historical strategy check",""]
    if bt:
        lines += [f"Generated: {bt['generated_at']}. {bt['bars']} synchronized 15-minute bars.","","| Period | Return | Max DD | Trades | Win rate |","|---|---:|---:|---:|---:|"]
        for p in bt["segments"]:
            lines.append(f"| {p['label']} ({p['start']} – {p['end']}) | {pct(p['return_pct'])} | {pct(p['max_drawdown_pct'])} | {p['closed_trades']} | {pct(p['win_rate'])} |")
    else:
        lines += ["No historical test published yet. Run the workflow with the backtest option."]
    lines += ["","Prices are completed public Kraken Futures candles. Fills, fees, funding, liquidation and P&L are estimates. GitHub runs can be late; this is a candle-replay simulator, not an always-connected trading engine.",""]
    return "\n".join(lines)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--backtest",action="store_true")
    args = parser.parse_args()
    c = config()
    now = int(time.time())
    sp, bp, dp = ROOT/"state.json", ROOT/"backtest.json", ROOT/"DASHBOARD.md"
    s = read_json(sp) if sp.exists() else new_state(c)
    if s["version"] != VERSION:
        raise RuntimeError("State version mismatch; refusing reset.")
    bt = read_json(bp) if bp.exists() else None
    names = {}
    try:
        # Never backfill trades from before activation. First run skips the current in-progress candle.
        want_bt = args.backtest or bt is None
        warning = ""
        if want_bt:
            try:
                times,data,names = load_market(now,2100)
                if len(times) < 1000:
                    warning = " • historical test unavailable: insufficient history"
            except Exception as exc:
                warning = " • historical test unavailable; continuing with recent data"
                print("Historical data warning:",exc)
                times,data,names = load_market(now,600)
        else:
            times,data,names = load_market(now,600)
        if s["cursor"] is None:
            s["cursor"] = now//BAR*BAR
            s["marks"] = {k:v[-1].c for k,v in data.items()}
            s["signals"] = {k:signal(v[-WARM:]) for k,v in data.items()}
        else:
            next_t = s["cursor"]+BAR
            if next_t <= times[-1] and (next_t not in times or times.index(next_t) < WARM):
                raise RuntimeError("Data gap or insufficient warm-up since last processed candle; refusing to skip")
            for i,t in enumerate(times):
                if t > s["cursor"]:
                    step(s,c,data,i)
        if want_bt and len(times) >= 1000:
            bt = backtest(c,times,data)
            write_json(bp,bt)
        status = "Drawdown halt" if s["halt"] else "Daily risk pause" if s["day_halt"] else "Active (paper)" if c["enabled"] else "Paused by configuration"
        write_json(sp,s)
        dp.write_text(report(s,bt,status+warning,now,names), encoding="utf-8")
        print(status, json.dumps(metrics(s)))
    except Exception as exc:
        # Preserve persisted state on failure, publish visibly stale status, and fail the run.
        old = read_json(sp) if sp.exists() else new_state(c)
        dp.write_text(report(old,bt,"DATA/ENGINE ERROR — state not advanced",now,names), encoding="utf-8")
        print(f"ERROR: {exc}")
        raise SystemExit(1)

if __name__ == "__main__":
    main()
