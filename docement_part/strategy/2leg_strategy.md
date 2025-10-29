# 2 Leg Strategy Guide

## Overview and Uses of 2-Leg Strategies

A 2-leg strategy in options or futures trading involves simultaneously entering two related positions (referred to as "legs") to achieve a specific trading objective. These legs can be combinations of calls, puts, futures, or even mixing options with underlying assets. In the Indian market (e.g., NSE and BSE), 2-leg strategies are popular for their ability to manage risk while capitalizing on market movements, volatility, or range-bound conditions. They are commonly used on indices like Nifty 50, Bank Nifty, or individual stocks via futures and options (F&O) segments.

Key uses of 2-leg strategies include directional trading, such as betting on moderate price movements with strategies like a Bull Call Spread for bullish views with limited risk. They are also used for hedging, like combining a Protective Put with a long stock position to protect against downside risk. Volatility plays, such as a Long Straddle (buying a call and put at the same strike) profit from expected price swings, ideal for high-volatility events like earnings or budget announcements. Income generation is another use, where traders sell options for premium, such as a Covered Call, selling a call against owned stock. Range Breakout strategies trigger trades when prices break a defined range, suitable for volatile sessions. Overnight or positional plays like BTST (Buy Today, Sell Tomorrow) or STBT (Sell Today, Buy Tomorrow) hold positions across sessions to capture gaps or news-driven moves, reducing intraday noise.

Advantages include lower capital requirements compared to single-leg trades due to offsetting risks, defined risk-reward profiles (e.g., max loss limited to net premium paid), and flexibility in Indian markets with products like MIS (Margin Intraday Square-off for leverage), CNC (Cash and Carry for positional), and MTF (Margin Trading Facility). Risks involve time decay (theta) eroding option value, the need for precise timing in breakouts or BTST, and potential margin calls in positional trades. Common examples include Bull Call Spread (buy in-the-money/at-the-money call, sell out-of-the-money call) for moderate bullish moves, Bear Put Spread for bearish views, Long Straddle for volatility, Short Strangle for low volatility, and Covered Call for income. These align with the platform’s categories (Normal, Range Breakout, BTST/STBT) for automated execution. Traders should backtest on historical NSE data and account for transaction costs like brokerage and STT (~0.125% on options).

## Strategy Category Selection

After selecting the 2 Leg Strategy, the user is presented with three categories of strategies: Normal, Range Breakout, and BTST/STBT.

### Normal Category
This category is for standard 2-leg setups without specific timing triggers like ranges or overnight holds. It’s versatile for intraday or positional trades, ideal for directional or volatility-based strategies like spreads or straddles. Use when expecting steady market moves without extreme volatility.

The user fills in the following fields:

- **Strategy Name**  
  Enter a unique name that identifies the strategy. A descriptive name like "Nifty Bull Call Spread" helps track multiple strategies in "My Strategies." It should be concise (up to 50 characters) and include key elements like underlying or type for quick reference. No duplicates are allowed to avoid conflicts.

- **Underlying Symbol**  
  Select Exchange (e.g., NSE, BSE), Segment (e.g., Futures, Options), and search and select the Symbol. The underlying is the base asset (e.g., NIFTY, RELIANCE). NSE is preferred for liquidity in F&O; BSE for select stocks. Futures offer linear exposure, while Options provide non-linear leverage via premiums. The search uses autocomplete for accuracy. This ensures the strategy trades the intended asset, like Nifty options for index plays.

- **Trading Type**  
  Select Intraday or Positional. Intraday squares off the same day (auto at square-off time); Positional holds overnight or multiple days. Intraday suits volatile sessions, while Positional is for trends. In India, positional trades incur higher margins but avoid intraday leverage limits.

- **Product Type**  
  Choose MIS, CNC, or MTF. MIS (Margin Intraday Square-off) offers high leverage (up to 5x) for day trades with auto square-off and low margin (1/5th of positional). CNC (Cash and Carry) is for full delivery in positional trades with no leverage, requiring 100% of the value. MTF (Margin Trading Facility) provides 4x leverage for positional trades (up to 1 year) with interest charged and 25% initial margin. Select based on risk tolerance—MIS for quick profits, CNC for long holds.

- **Entry Time**  
  Set the time to start monitoring and execution. Format is HH:MM (e.g., 09:20 AM post-opening). This delays entry to avoid open volatility and aligns with strategy, like 10:00 AM for momentum builds.

- **Square-Off Time**  
  Set the time to automatically square off positions. Format is HH:MM (e.g., 03:15 PM for NSE equity close). This ensures exit before market close for intraday, preventing overnight risks, and is customizable for partial squares.

### Range Breakout Category
This builds on Normal fields for strategies triggering on price breaking a predefined range, like the high/low of a candle period. It’s ideal for breakout trades, such as buying on an upside breach in a Bull Call Spread. Use when markets are consolidating, like after a news lull.

In addition to the Normal Category fields:

- **Candle Start Time**  
  Set the time to begin breakout tracking. Format is HH:MM (e.g., 09:30 AM). This marks the range formation start, capturing the early-session range for intraday breakouts.

- **Candle End Time**  
  Set the end time for breakout monitoring. Format is HH:MM (e.g., 10:00 AM). This defines the range end; breakout is checked post-this. Short windows (15-30 min) suit high-probability setups; longer for positional trades.

### BTST / STBT Category
For overnight strategies: BTST (Buy Today, Sell Tomorrow) buys late-session expecting a gap-up; STBT (Sell Today, Buy Tomorrow) sells expecting a gap-down. Always positional, it suits low-volatility closes with news catalysts. Use to capture 1-2% overnight moves in NSE futures/options, though gaps increase risk.

Required fields:

- **Strategy Name**  
  As in Normal, e.g., "Nifty BTST Strangle."

- **Underlying Symbol (Exchange, Segment, Symbol)**  
  As in Normal; prefer Futures for BTST to avoid options expiry issues.

- **Trading Type**  
  Always Positional, mandatory for overnight holds; no intraday option.

- **Product Type**  
  CNC, MTF, or Normal. Avoid MIS (intraday-only). CNC is for full exposure; MTF for leverage. "Normal" likely means standard positional without extras.

- **Entry Time**  
  Define entry time. Late-session (e.g., 03:00 PM) for momentum confirmation filters false signals.

- **Next Day Square-Off Time**  
  Define square-off time for the following day. Format is HH:MM next day (e.g., 09:30 AM). This exits on open gaps and is adjustable for trends.

After completion, click Select to proceed.

## Leg Configuration (2 Legs)

Configure two legs for the strategy, like Leg 1: Buy Nifty Call, Leg 2: Sell Nifty Put. Legs can be in the same or different segments for spreads. ATM Type and Lot/Quantity are disabled (auto-calculated based on strategy/margin). This creates balanced exposure, like a debit spread for bullish views.

For each leg:

- **Exchange**  
  Select NSE or BSE. NSE is preferred for high liquidity (e.g., Nifty); BSE for niche stocks. This matches symbol availability.

- **Segment**  
  Choose Futures or Options. Futures provide linear delta-1 exposure; Options offer non-linear gamma/vega plays. Mix for hedges, like Future + Option.

- **Symbol**  
  Search and select, e.g., NIFTY, BANKNIFTY. Ensure liquidity with open interest above 100,000.

- **Contract**  
  Select from options, like weekly/monthly for options. Weekly suits short-term trades.

- **Expiry**  
  Pick expiry date, e.g., current week/month. Near-term expiries leverage theta decay; far for delta plays.

- **Trade Side**  
  Buy or Sell. Buy pays premium (long gamma); Sell collects premium (short theta). Use Buy low/Sell high for spreads.

- **Target Condition**  
  Select Money, Points, or Percentage. Money is a fixed amount (e.g., ₹5000 profit/leg). Points is price difference (e.g., 50 points on Nifty). Percentage is a percent of entry (e.g., 2%). Money suits absolute goals; Percentage for scaling.

- **Stop Loss Condition**  
  Select Money, Points, or Percentage. Similar to Target, this manages risk, like 1% stop loss for volatility control.

After both legs are configured, click Select.

## Advanced Strategy Parameters

Fine-tune for risk and execution, optimizing for market conditions like trailing stop loss in trends.

Configurable fields:

- **Master Target and Master Stop Loss**  
  Combined for the entire strategy. Aggregates both legs’ P&L, like a Master Target of ₹10,000 net. Types are Money, Points, or Percentage. This enables holistic exits versus per-leg, preventing over-holding.

- **Square-Off by Fixed Time**  
  Enable and set Exit Before Expiry Days and Square-Off Time. Auto-exits X days pre-expiry (e.g., 1 day) at a set time, avoiding illiquidity near expiry.

- **Condition Checking Time**  
  Define delay in minutes after market opens, e.g., 5 minutes. This stabilizes signals post-open volatility.

- **Working Days**  
  Select days for execution, like Monday-Friday checkboxes. Skip holidays or low-volatility days, such as only Tuesday-Thursday.

- **Required Margin**  
  Specify margin needed, a minimum amount auto-estimated. This ensures account sufficiency and alerts on shortfalls.

Options available:

- **Square Off All Legs when one leg hits target/stop loss**  
  Closes the entire position on a single-leg trigger, maintaining delta neutrality.

- **Trail Stop Loss to Cost on other leg’s stop loss**  
  Moves stop loss to breakeven on the surviving leg, locking profits in partial hits.

- **Square Off Position on Rejection**  
  Exits if an order is rejected, like due to insufficient margin, automating error handling.

- **Allow Late Trading Prevention**  
  Blocks entries post-deadline, ensuring regulatory compliance like NSE cutoffs.

- **Consider Closed Trades PNL for Master Target and Stop Loss**  
  Includes past trades in net calculations, enabling cumulative tracking for multi-entry days.

Click Save to complete setup.

## Deploying the Strategy

1. Go to My Strategies.
2. Select the created strategy.
3. Open the three-dot menu and choose Deploy.
4. Select deployment mode:  
   - Paper Trading: Simulated execution with no real money, used for backtesting live conditions.  
   - Live Trading: Real-market trades, used after validation.
5. Select Order Execution Type:  
   - Market Order: Executes at current price; fast but with slippage risk, suitable for volatile opens.  
   - Limit Order: Executes at a specified price; may not fill, ideal for precise entries.  
   - Pseudo Order: Simulated for testing, used for dry runs.
6. Click Deploy.

## Monitoring Strategy Execution

Access the Terminal Section → Live Trading or Paper Trading tab.

Monitor:  
- Real-time leg status: Shows P&L, delta per leg; alerts on breaches.  
- MTM Chart: Mark-to-Market graph tracks intraday swings.  
- Execution logs: Timestamps orders/fills for debugging issues.  
- Net positions: Aggregated exposure and margin utilization.  
- Broker margin details: Real-time from broker API; warns on low margins.  
- Order Book and Trade Book: Tracks pending/executed orders for audit trail.

User actions:  
- Start: Initiates monitoring.  
- Pause: Halts new entries while existing positions run.  
- Square Off: Manually exits all positions.  
- Match Position: Aligns with manual trades.  
- Refresh: Updates data.

## Strategy Completion

The strategy ends when:  
- Square-Off Time is reached.  
- Target or Stop Loss is hit.  
- User stops it manually.

A summary of trades, P&L, and margin use is displayed. The post-run report includes win rate, average hold time, and ROI, useful for performance analysis and tweaking, like adjusting stop loss percentage if frequently hit. Export for tax/compliance in India.