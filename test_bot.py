import copy
import math
import unittest
from unittest.mock import patch
import bot

class EngineTests(unittest.TestCase):
    def setUp(self):
        self.c = bot.config()
        self.s = bot.new_state(self.c)
        self.sig = {"side": 1, "distance": 2, "regime": "Momentum"}
        self.t = 1700000100 // bot.BAR * bot.BAR

    def open(self, side=1):
        self.sig["side"] = side
        bot.entry(self.s,self.c,"BTC",self.sig,100,{"BTC":100},self.t)
        return self.s["positions"]["BTC"]

    def test_initial_balance_and_cap(self):
        self.assertEqual(self.s["cash"],10000)
        p=self.open()
        self.assertGreater(p["leverage"],0)
        self.assertLessEqual(p["leverage"],25)
        self.assertLessEqual(p["margin"],7000)
        self.assertLess(p["liquidation"],p["stop"])
        self.assertLess(p["stop"],p["entry"])
        self.assertGreater(p["target"],p["entry"])

    def test_long_target_net(self):
        p=self.open()
        bot.close(self.s,self.c,"BTC",p["target"],self.t+900,"Target")
        net=self.s["closed"][0]["pnl"]
        self.assertGreater(net,0)
        self.assertAlmostEqual(self.s["cash"],10000+net)
        self.assertEqual(self.s["wins"],1)

    def test_short_stop(self):
        p=self.open(-1)
        self.assertGreater(p["liquidation"],p["stop"])
        bot.close(self.s,self.c,"BTC",p["stop"],self.t+900,"Stop")
        self.assertLess(self.s["closed"][0]["pnl"],0)
        self.assertAlmostEqual(self.s["cash"],10000+self.s["closed"][0]["pnl"])

    def test_pessimistic_dual_touch_and_gap(self):
        p=self.open()
        b=bot.Candle(self.t,100,105,95,101)
        self.assertEqual(bot.exit_price(p,b)[1],"Stop")
        gap=bot.Candle(self.t,90,92,89,91)
        self.assertEqual(bot.exit_price(p,gap)[1],"Estimated liquidation")

    def test_fees_and_funding_accounting(self):
        p=self.open()
        self.s["cash"]-=.25
        self.s["funding"]+=.25
        p["funding"]+=.25
        bot.close(self.s,self.c,"BTC",101,self.t+900,"Test")
        self.assertAlmostEqual(self.s["cash"]-10000,self.s["closed"][0]["pnl"])
        self.assertGreater(self.s["fees"],0)

    def test_daily_and_permanent_halt(self):
        bot.risk_stop(self.s,self.c,{},self.t)
        self.s["cash"]=9600
        bot.risk_stop(self.s,self.c,{},self.t+900)
        self.assertTrue(self.s["day_halt"])
        bot.entry(self.s,self.c,"BTC",self.sig,100,{"BTC":100},self.t+900)
        self.assertFalse(self.s["positions"])
        bot.risk_stop(self.s,self.c,{},self.t+86400)
        self.assertFalse(self.s["day_halt"])
        self.s["cash"]=7900
        bot.risk_stop(self.s,self.c,{},self.t+86400)
        self.assertTrue(self.s["halt"])

    def test_no_future_data_and_duplicate_replay(self):
        data={}
        for coin in bot.COINS:
            data[coin]=[bot.Candle(self.t+i*900,100+i*.2,101+i*.2,99+i*.2,100.1+i*.2,100) for i in range(120)]
        observed=[]
        def record(history):
            observed.append(history[-1].t)
            return self.sig
        with patch("bot.signal",side_effect=record):
            bot.step(self.s,self.c,data,100)
        self.assertEqual(observed[:3],[data["BTC"][99].t]*3)
        snapshot=copy.deepcopy(self.s)
        bot.step(self.s,self.c,data,100)
        self.assertEqual(snapshot,self.s)

    def test_skip_incomplete_and_invalid_candle(self):
        row={"time":self.t*1000,"open":"100","high":"102","low":"99","close":"101","volume":1}
        self.assertFalse(bot.parse_candles([row],self.t+100))
        self.assertIn(self.t,bot.parse_candles([row],self.t+900))
        with self.assertRaises(ValueError):
            bot.parse_candles([dict(row,high="98")],self.t+900)

    def test_deterministic_backtest(self):
        n=540
        data={}
        for j,k in enumerate(bot.COINS):
            prices=[100+j*10+12*math.sin(i/23)+i*.03 for i in range(n+1)]
            data[k]=[bot.Candle(self.t+i*900,prices[i],max(prices[i],prices[i+1])+1,min(prices[i],prices[i+1])-1,prices[i+1]) for i in range(n)]
        times=[x.t for x in data["BTC"]]
        a=bot.backtest(self.c,times,data)
        b=bot.backtest(self.c,times,data)
        self.assertEqual(a["segments"],b["segments"])
        self.assertEqual(len(a["segments"]),2)
        for seg in a["segments"]:
            self.assertTrue(math.isfinite(seg["equity"]))

if __name__=="__main__":
    unittest.main()
