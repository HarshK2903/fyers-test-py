from fyers_apiv3 import fyersModel
import json
from datetime import datetime
import os 
from dotenv import load_dotenv
load_dotenv()
# ── Fill these in ──────────────────────────────────────
client_id    = os.getenv("client_id")  
access_token = os.getenv("access_token")
# ───────────────────────────────────────────────────────

fyers = fyersModel.FyersModel(
    token     = access_token,
    is_async  = False,
    client_id = client_id,
    log_path  = ""
)

# ── Helper Functions ────────────────────────────────────

def print_header(title):
    print("\n" + "═" * 50)
    print(f"  {title}")
    print("═" * 50)

def print_field(label, value, indent=0):
    spaces = "  " * indent
    print(f"{spaces}  {label:<25} : {value}")

def check_response(response):
    """Returns True if API call was successful"""
    return response.get("s") == "ok" or response.get("code") == 200

# ═══════════════════════════════════════════════════════
# 1. PROFILE
# ═══════════════════════════════════════════════════════

print_header("👤 USER PROFILE")
response = fyers.get_profile()

if check_response(response):
    d = response["data"]
    print_field("Fyers ID",       d.get("fy_id"))
    print_field("Name",           d.get("name"))
    print_field("Email",          d.get("email_id"))
    print_field("Mobile",         d.get("mobile_number"))
    print_field("PAN",            d.get("PAN"))
    print_field("TOTP Enabled",   d.get("totp"))
    print_field("DDPI Enabled",   d.get("ddpi_enabled"))
    print_field("MTF Enabled",    d.get("mtf_enabled"))
    print_field("PIN Changed On", d.get("pin_change_date"))
else:
    print(f"  ❌ Error: {response.get('message')}")

# ═══════════════════════════════════════════════════════
# 2. FUNDS
# ═══════════════════════════════════════════════════════

print_header("💰 FUNDS & BALANCE")
response = fyers.funds()

if check_response(response):
    print(f"  {'Category':<30} {'Equity':>12} {'Commodity':>12}")
    print("  " + "-" * 56)
    for item in response.get("fund_limit", []):
        title     = item.get("title", "")
        equity    = item.get("equityAmount", 0)
        commodity = item.get("commodityAmount", 0)
        print(f"  {title:<30} {equity:>12.2f} {commodity:>12.2f}")
else:
    print(f"  ❌ Error: {response.get('message')}")

# ═══════════════════════════════════════════════════════
# 3. HOLDINGS
# ═══════════════════════════════════════════════════════

print_header("📦 HOLDINGS")
response = fyers.holdings()

if check_response(response):
    overall = response.get("overall", {})
    print(f"  Total Holdings    : {overall.get('count_total', 0)}")
    print(f"  Total Investment  : ₹{overall.get('total_investment', 0):,.2f}")
    print(f"  Current Value     : ₹{overall.get('total_current_value', 0):,.2f}")
    print(f"  Total P&L         : ₹{overall.get('total_pl', 0):,.2f}")
    print(f"  P&L %             : {overall.get('pnl_perc', 0):.2f}%")

    holdings = response.get("holdings", [])
    if holdings:
        print(f"\n  {'Symbol':<20} {'Qty':>6} {'Avg Price':>10} {'LTP':>10} {'P&L':>10}")
        print("  " + "-" * 60)
        for h in holdings:
            print(f"  {h.get('symbol',''):<20}"
                  f" {h.get('quantity',0):>6}"
                  f" {h.get('costPrice',0):>10.2f}"
                  f" {h.get('ltp',0):>10.2f}"
                  f" {h.get('pl',0):>10.2f}")
    else:
        print("\n  ℹ️  No holdings found")
else:
    print(f"  ❌ Error: {response.get('message')}")

# ═══════════════════════════════════════════════════════
# 4. LIVE QUOTE
# ═══════════════════════════════════════════════════════

print_header("📈 LIVE QUOTE — NSE:SBIN-EQ")
data     = {"symbols": "NSE:SBIN-EQ"}
response = fyers.quotes(data)

if check_response(response):
    for item in response.get("d", []):
        v = item.get("v", {})
        symbol    = item.get("n", "")
        ltp       = v.get("lp", 0)
        change    = v.get("ch", 0)
        change_p  = v.get("chp", 0)
        direction = "▲" if change >= 0 else "▼"

        print(f"\n  {symbol}  {direction} ₹{ltp:.2f}  ({change:+.2f} | {change_p:+.2f}%)\n")
        print_field("Open",         f"₹{v.get('open_price', 0):.2f}")
        print_field("High",         f"₹{v.get('high_price', 0):.2f}")
        print_field("Low",          f"₹{v.get('low_price', 0):.2f}")
        print_field("Prev Close",   f"₹{v.get('prev_close_price', 0):.2f}")
        print_field("Volume",       f"{v.get('volume', 0):,}")
        print_field("Avg Price",    f"₹{v.get('atp', 0):.2f}")
        print_field("Bid",          f"₹{v.get('bid', 0):.2f}")
        print_field("Ask",          f"₹{v.get('ask', 0):.2f}")
else:
    print(f"  ❌ Error: {response.get('message')}")

# ═══════════════════════════════════════════════════════
# 5. HISTORICAL DATA
# ═══════════════════════════════════════════════════════

print_header("📊 HISTORICAL DATA — NSE:SBIN-EQ (Daily)")

# ⚠️ Fix for -403 error:
# Go to https://myapi.fyers.in/dashboard
# → Edit your App → Enable "Historical Data" permission
# → Save → Re-run step1 and step2 to get a fresh access token

data = {
    "symbol"     : "NSE:SBIN-EQ",
    "resolution" : "D",
    "date_format": "0",
    "range_from" : "1622097600",
    "range_to"   : "1622097685",
    "cont_flag"  : "1"
}
response = fyers.history(data)

if check_response(response):
    candles = response.get("candles", [])
    print(f"\n  {'Date':<14} {'Open':>8} {'High':>8} {'Low':>8} {'Close':>8} {'Volume':>12}")
    print("  " + "-" * 62)
    for candle in candles:
        ts     = candle[0]
        date   = datetime.fromtimestamp(ts).strftime("%d-%m-%Y")
        o, h, l, c, vol = candle[1], candle[2], candle[3], candle[4], candle[5]
        print(f"  {date:<14} {o:>8.2f} {h:>8.2f} {l:>8.2f} {c:>8.2f} {vol:>12,}")
else:
    code = response.get("code")
    msg  = response.get("message")
    print(f"\n  ❌ Error {code}: {msg}")
    if code == -403:
        print("\n  ─── HOW TO FIX ───────────────────────────────")
        print("  1. Go to https://myapi.fyers.in/dashboard")
        print("  2. Click Edit on your app")
        print("  3. Enable 'Historical Data' permission")
        print("  4. Save the app")
        print("  5. Re-run step1_get_auth_code.py")
        print("  6. Re-run step2_get_access_token.py")
        print("  7. Paste new token here and run again")
        print("  ──────────────────────────────────────────────")

# ═══════════════════════════════════════════════════════
# 6. MARKET DEPTH
# ═══════════════════════════════════════════════════════

print_header("🏦 MARKET DEPTH — NSE:SBIN-EQ")
data     = {"symbol": "NSE:SBIN-EQ", "ohlcv_flag": "1"}
response = fyers.depth(data)

if check_response(response):
    depth = response.get("d", {}).get("NSE:SBIN-EQ", {})

    print(f"\n  LTP         : ₹{depth.get('ltp', 0):.2f}")
    print(f"  Open        : ₹{depth.get('o', 0):.2f}")
    print(f"  High        : ₹{depth.get('h', 0):.2f}")
    print(f"  Low         : ₹{depth.get('l', 0):.2f}")
    print(f"  Volume      : {depth.get('v', 0):,}")
    print(f"  Upper Ckt   : ₹{depth.get('upper_ckt', 0):.2f}")
    print(f"  Lower Ckt   : ₹{depth.get('lower_ckt', 0):.2f}")

    print(f"\n  {'── BIDS (BUY)':<30} {'── ASKS (SELL)'}")
    print(f"  {'Price':>10} {'Volume':>10} {'Orders':>8}   {'Price':>10} {'Volume':>10} {'Orders':>8}")
    print("  " + "-" * 70)

    bids = depth.get("bids", [])
    asks = depth.get("ask", [])
    for i in range(5):
        bid = bids[i] if i < len(bids) else {}
        ask = asks[i] if i < len(asks) else {}
        bp  = bid.get("price", 0)
        bv  = bid.get("volume", 0)
        bo  = bid.get("ord", 0)
        ap  = ask.get("price", 0)
        av  = ask.get("volume", 0)
        ao  = ask.get("ord", 0)
        print(f"  {bp:>10.2f} {bv:>10,} {bo:>8}   {ap:>10.2f} {av:>10,} {ao:>8}")
else:
    print(f"  ❌ Error: {response.get('message')}")

# ═══════════════════════════════════════════════════════
# 7. ORDERBOOK
# ═══════════════════════════════════════════════════════

print_header("📋 ORDERBOOK (Today's Orders)")
response = fyers.orderbook()

if check_response(response):
    orders = response.get("orderBook", [])
    if orders:
        print(f"\n  {'Symbol':<20} {'Side':>6} {'Qty':>6} {'Type':>8} {'Status':>12} {'Price':>10}")
        print("  " + "-" * 68)
        side_map   = {1: "BUY", -1: "SELL"}
        type_map   = {1: "Limit", 2: "Market", 3: "Stop", 4: "StopLimit"}
        status_map = {1: "Cancelled", 2: "Traded", 4: "Transit",
                      5: "Rejected", 6: "Pending", 20: "Open", 21: "AfterMktOpen"}
        for o in orders:
            print(f"  {o.get('symbol',''):<20}"
                  f" {side_map.get(o.get('side'), '?'):>6}"
                  f" {o.get('qty', 0):>6}"
                  f" {type_map.get(o.get('type'), '?'):>8}"
                  f" {status_map.get(o.get('status'), '?'):>12}"
                  f" {o.get('limitPrice', 0):>10.2f}")
    else:
        print("  ℹ️  No orders placed today")
else:
    print(f"  ❌ Error: {response.get('message')}")

# ═══════════════════════════════════════════════════════
# 8. POSITIONS
# ═══════════════════════════════════════════════════════

print_header("📌 OPEN POSITIONS")
response = fyers.positions()

if check_response(response):
    overall   = response.get("overall", {})
    positions = response.get("netPositions", [])

    print(f"  Open Positions : {overall.get('count_open', 0)}")
    print(f"  Total P&L      : ₹{overall.get('pl_total', 0):,.2f}")
    print(f"  Realized P&L   : ₹{overall.get('pl_realized', 0):,.2f}")
    print(f"  Unrealized P&L : ₹{overall.get('pl_unrealized', 0):,.2f}")

    if positions:
        print(f"\n  {'Symbol':<20} {'Qty':>6} {'Avg':>10} {'LTP':>10} {'P&L':>10}")
        print("  " + "-" * 60)
        for p in positions:
            print(f"  {p.get('symbol',''):<20}"
                  f" {p.get('netQty', 0):>6}"
                  f" {p.get('avgPrice', 0):>10.2f}"
                  f" {p.get('ltp', 0):>10.2f}"
                  f" {p.get('pl', 0):>10.2f}")
    else:
        print("\n  ℹ️  No open positions")
else:
    print(f"  ❌ Error: {response.get('message')}")

# ═══════════════════════════════════════════════════════
# 9. TRADEBOOK
# ═══════════════════════════════════════════════════════

print_header("🔄 TRADEBOOK (Today's Trades)")
response = fyers.tradebook()

if check_response(response):
    trades = response.get("tradeBook", [])
    if trades:
        print(f"\n  {'Symbol':<20} {'Side':>6} {'Qty':>6} {'Price':>10} {'Time'}")
        print("  " + "-" * 60)
        side_map = {1: "BUY", -1: "SELL"}
        for t in trades:
            print(f"  {t.get('symbol',''):<20}"
                  f" {side_map.get(t.get('side'), '?'):>6}"
                  f" {t.get('tradedQty', 0):>6}"
                  f" {t.get('tradePrice', 0):>10.2f}"
                  f"  {t.get('orderDateTime','')}")
    else:
        print("  ℹ️  No trades executed today")
else:
    print(f"  ❌ Error: {response.get('message')}")

print("\n" + "═" * 50)
print("  ✅ Done")
print("═" * 50 + "\n")
 