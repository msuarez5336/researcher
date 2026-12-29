"""Writes evidence/LEAD.jsonl. Own calculations quote the CSV row they come from, so check_quotes.py can check them."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CB = "https://cdn.cboe.com/api/global/us_indices/daily_prices/"
def row(f, *keys):
    for l in open(f"{R}/calc/{f}.csv"):
        if all(k in l for k in keys): return l.strip()
    raise SystemExit((f, keys))
idx = {}
for l in open(f"{R}/pages/index.jsonl"):
    d = json.loads(l)
    if d.get("file"): idx[d["url"]] = d["file"]
out = []
def own(i, claim, f, keys, src, stance="supports"):
    link = f"https://finance.yahoo.com/quote/{src[2:]}/history/" if src.startswith("y:") else CB + src + "_History.csv"
    out.append(dict(id=f"LEAD-{i}", sq="LEAD", claim=claim, quote=row(f, *keys), url=link, title=f"Own calculation, calc/{f}.csv from Cboe and Yahoo daily data", date="2026-12-28", grade="B", kind="evidence", stance=stance, verified=True, page=f"{R}/calc/{f}.csv"))
def src(i, claim, quote, key, grade="B", date="unknown"):
    u = [k for k in idx if key in k][0]
    out.append(dict(id=f"LEAD-{i}", sq="LEAD", claim=claim, quote=quote, url=u, title=key, date=date, grade=grade, kind="evidence", stance="supports", verified=True, page=idx[u]))
own(1, "VIX averaged 4.1 volatility points above the S&P 500's realised volatility over the next 30 calendar days, Jan 1990 to Nov 2026 (gross, close-to-close).", "vrp", ["S&P 500 30d (VIX),all"], "VIX")
own(2, "The same gap was 3.7 points from 2010 to 2026.", "vrp", ["30d (VIX),2010-2026"], "VIX")
own(3, "The fall in the 30-day gap after 2010 (-0.55 points) is not statistically significant (t -0.8).", "decay", ["vol points"], "VIX")
own(4, "In variance points, S&P 500 beta explains about 16% of the 30-day premium in 1990-2009.", "vrp_beta_gap", ["1990-2009,gap"], "VIX")
own(5, "In variance points, S&P 500 beta explains about 87% of the 30-day premium in 2010-2026, and the remaining alpha is not significant (t 0.2).", "vrp_beta_gap", ["2010-2026,gap"], "VIX")
own(6, "Measured as payoff per unit of premium, the 2010-2026 alpha is still positive (t 3.2) and beta explains about 38%.", "vrp_beta_gap", ["2010-2026,payoff"], "VIX", "opposes")
own(7, "PUT 2010-2026: 8.1% a year, Sharpe 0.71, against 13.9% and 0.88 for the S&P 500; 9.8% for a stock and T-bill mix of equal volatility; alpha -0.4% (t -0.3).", "strategies", ["PUT,2010-01 to 2026"], "PUT")
own(8, "BXM 2010-2026: 7.2% a year, Sharpe 0.61; equal-volatility mix 10.1%.", "strategies", ["BXM,2010-01 to 2026"], "BXM")
own(9, "WPUT (weekly) 2010-2026: 4.5% a year, Sharpe 0.38, alpha -3.2% a year (t -2.4), before costs.", "strategies", ["WPUT,2010-01 to 2026"], "WPUT")
own(10, "CNDR (iron condor) 2010-2026: 0.3% a year, below T-bills, before costs.", "strategies", ["CNDR,2010-01 to 2026"], "CNDR")
own(11, "BFLY (iron butterfly) 2010-2026: -3.2% a year, before costs.", "strategies", ["BFLY,2010-01 to 2026"], "BFLY")
own(12, "CNDR alpha fell by 6.5 points a year after 2010 (t -2.8).", "alpha_change", ["CNDR"], "CNDR")
own(13, "Adding a 5% out-of-the-money put to an at-the-money put seller gave up about 52% of the excess return, 2010-2026, and cut the worst monthly drawdown from -20.7% to -10.5%.", "wings", ["share_of_excess_given_up"], "PPUT")
own(14, "Since May 2022 the average payoff per one-day variance sale was 0.118 of premium, against 0.257 for 30 days.", "horizon", ["VIX1D"], "VIX1D")
own(15, "WTPI (formerly PUTW) Mar 2016 to Dec 2026: 7.8% a year net of fees against 10.9% for an equal-volatility SPY and T-bill mix.", "funds", ["WTPI,"], "y:WTPI")
own(16, "GATEX Jan 2010 to Dec 2026: 5.5% a year net against 7.3% for an equal-volatility SPY mix; alpha -1.4% a year (t -2.7).", "funds", ["GATEX 2010 on"], "y:GATEX")
own(17, "PUT fell 28.9% in Feb-Mar 2020 and regained its high after 322 days.", "events", ["Mar 2020,PUT,"], "PUT")
own(18, "PUTY fell 29.8% on 19 October 1987 against 20.5% for the S&P 500 price index (back-filled index).", "events", ["Oct 1987,PUTY"], "PUTY")
own(19, "Gold miners (GDX) implied volatility did not exceed realised by a significant margin (0.5 points, t 0.5), 2011-2026 with a gap.", "vrp", ["GDX 30d", ",all"], "VXGDX", "opposes")
own(20, "Treasury bond ETF (TLT) implied minus realised was 1.5 points, 2004-2026.", "vrp", ["TLT 30d", ",all"], "VXTLT")
own(21, "Gold ETF (GLD) implied minus realised was 2.3 points, 2009-2026.", "vrp", ["GLD 30d", ",all"], "GVZ")
own(22, "Oil fund (USO) implied minus realised was 6.1 points, 2009-2026.", "vrp", ["USO 30d", ",all"], "OVX")
own(23, "JEPI Jun 2020 to Dec 2026: 10.6% a year net against 11.7% for an equal-volatility SPY mix.", "funds", ["JEPI,"], "y:JEPI")
own(24, "CNDR did not regain its February 2020 high until 24 April 2023.", "events", ["Mar 2020,CNDR"], "CNDR")
own(25, "The post-2010 beta share depends on one month: without the month-end of 28 February 2020 beta explains about 40% and the alpha is significant (t 4.0).", "vrp_beta_gap", ["without 2020-02-28,gap"], "VIX", "opposes")
L = "LiandMiller"
src(30, "Li and Miller, Dec 2010 to Dec 2019, S&P 500, monthly expiries, after full bid-ask spread and margin: straddle 1.89% and 5% strangle 3.40% a month on margin.", "the-money short straddle and the 5% out-of-the-money short strangle had positive monthly returns, 1.89% and 3.40%, respectively.", L, date="2025")
src(31, "Same study, weekly expiries: straddle 0.17% and 5% strangle 2.30% a month on margin.", "both strategies fell—to 0.17% and 2.30%, respectively.", L, date="2025")
src(32, "Same study, monthly, mid prices: insurance took about half the dollar return of the short straddle.", "On average the insurance feature, however, erodes half of the dollar returns ($4.48 and $4.19) of the (uninsured) short straddle strategy.", L, date="2025")
src(33, "Same study, weekly, after spread: the insured straddle and the iron butterfly lost money on average.", "straddle strategy and the long iron butterfly strategy produce losses on average (-0.59% and -0.69%, respectively).", L, date="2025")
src(34, "Same study, February to May 2020: monthly and weekly short strangles lost 92% and 81% of ten years of cumulative profit.", "92% and 81%, respectively, of their past 10-year cumulative profits due to the 2020 Covid-19", L, date="2025")
src(35, "Same study, Jan 2020 to Feb 2021, monthly: the iron condor lost 2.97% a month on average against 5.88% for the strangle.", "reduce the monthly loss to -2.97%, on average, compared to the -5.88% average loss in the short strangle strategy.", L, date="2025")
src(36, "Santa-Clara and Saretto: with margin calls, a portfolio including a short near-maturity 5% strangle went from 2.7% to -1.0% a month.", "After adjusting for the margin calls, the portfolio averaged a negative return of -1.0% and a negative CE of -1.6% per month.", "santa_clara")
src(37, "In the weekly scheme of Li and Miller, crash insurance did not reduce the 2020 losses.", "Unlike the monthly trading scheme, the strategies employing crash insurance did not mitigate the losses.", L, date="2025")
with open(f"{R}/evidence/LEAD.jsonl", "w") as f:
    for d in out: f.write(json.dumps(d, ensure_ascii=False) + "\n")
print(len(out))
