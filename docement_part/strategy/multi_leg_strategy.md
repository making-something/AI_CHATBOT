# Multi-Leg Strategy Guide

## Overview and Uses of Multi-Leg Strategies

A multi-leg strategy in options or futures trading involves simultaneously entering multiple related positions (referred to as "legs") to achieve a specific trading objective. These legs can include combinations of calls, puts, futures, or options with underlying assets, with the number of legs varying based on the strategy's complexity (e.g., 2, 4, 6, or more). In the Indian market, particularly on exchanges like NSE and BSE, multi-leg strategies are advanced tools for sophisticated risk management and capitalizing on market movements, volatility, or range-bound conditions. They are used on indices like Nifty 50, Bank Nifty, or individual stocks in the futures and options (F&O) segment, offering highly customizable setups for tailored trading approaches.

Key uses of multi-leg strategies include complex directional trading, such as combining multiple spreads (e.g., Bull Call Spread with Bear Put Spread) to target nuanced price movements with capped risk. They excel in hedging intricate portfolios, balancing multiple options or futures to mitigate risks across various market scenarios. Volatility plays, such as modified Butterfly Spreads or Condors with additional legs, benefit from predictable price ranges or volatility shifts, ideal for stable or event-driven markets. Income generation is another use, where traders sell multiple options for premium, like in an extended Iron Condor, to maximize yield. Range Breakout strategies trigger trades when prices breach defined ranges, suitable for volatile sessions. Overnight strategies like BTST (Buy Today, Sell Tomorrow) or STBT (Sell Today, Buy Tomorrow) hold positions across sessions to capture gaps or news-driven moves, minimizing intraday volatility exposure.

Advantages include highly tailored risk-reward profiles, often limiting losses to net premiums paid, and the ability to offset risks across multiple legs, reducing capital requirements compared to single-leg trades. They leverage Indian market products like MIS (Margin Intraday Square-off for leverage), CNC (Cash and Carry for positional), and MTF (Margin Trading Facility). Risks include time decay (theta) eroding option values, complex setup requiring precise timing and coordination, and potential margin calls for positional trades. Common examples include Iron Condors (sell OTM call/put, buy further OTM call/put, scalable with additional legs), Butterfly Spreads (buy ITM/OTM options, sell multiple ATM options), or multi-leg straddles for volatility plays. These align with the platform’s categories (Normal, Range Breakout, BTST/STBT) for automated execution. Traders should backtest using historical NSE data and account for transaction costs like brokerage and STT (~0.125% on options).

## Strategy Category Selection

After selecting the Multi-Leg Strategy, the user is presented with three categories: Normal, Range Breakout, and BTST/STBT.

### Normal Category
This category supports standard multi-leg setups without specific timing triggers like ranges or overnight holds. It’s ideal for complex strategies like multi-leg spreads, Butterflies, or Condors, suitable for intraday or positional trades targeting directional, volatility-based, or range-bound outcomes. Use when expecting controlled market moves or specific volatility patterns.

Required fields:

- **Strategy Name**  
  Enter a unique name to identify the strategy. A descriptive name like "Nifty Multi-Leg Condor" aids in tracking within "My Strategies." Keep it concise (up to 50 characters) and include key elements like underlying or strategy type. Duplicates are not allowed to prevent conflicts.

- **Underlying Symbol**  
  Select Exchange (e.g., NSE, BSE), Segment (e.g., Futures, Options), and search and select the Symbol. The underlying is the base asset, such as NIFTY or RELIANCE. NSE is preferred for F&O liquidity; BSE for select stocks. Futures offer linear exposure, while Options provide non-linear leverage via premiums. Autocomplete search ensures accuracy. This field ensures the strategy targets the intended asset, like Nifty options for index plays.

- **Trading Type**  
  Select Intraday or Positional. Intraday squares off the same day (auto at square-off time); Positional holds overnight or multiple days. Intraday suits volatile sessions, while Positional is for multi-day trends. Positional trades in India require higher margins but bypass intraday leverage limits.

- **Product Type**  
  Choose MIS, CNC, or MTF. MIS (Margin Intraday Square-off) provides high leverage (up to 5x) for day trades with auto square-off, requiring low margin (1/5th of positional). CNC (Cash and Carry) is for full delivery in positional trades, requiring 100% of the value with no leverage. MTF (Margin Trading Facility) offers 4x leverage for positional trades (up to 1 year) with interest charged and 25% initial margin. Select based on risk tolerance—MIS for quick profits, CNC for long holds.

- **Entry Time**  
  Set the time to start monitoring and execution, in HH:MM format (e.g., 09:20 AM post-opening). This delays entry to avoid opening volatility, aligning with strategies like entering at 10:00 AM for momentum builds.

- **Square-Off Time**  
  Set the time to automatically square off positions, in HH:MM format (e.g., 03:15 PM for NSE equity close). This ensures exit before market close for intraday trades, preventing overnight risks, and is customizable for partial squares.

### Range Breakout Category
This builds on Normal fields for strategies triggered by prices breaking a predefined range, like the high/low of a candle period. It’s ideal for breakout trades, such as entering a multi-leg spread when a range is breached. Use during consolidating markets, like post-news periods.

Additional fields:

- **Candle Start Time**  
  Set the time to begin breakout tracking, in HH:MM format (e.g., 09:30 AM). This marks the start of range formation, capturing early-session ranges for intraday breakouts.

- **Candle End Time**  
  Set the end time for breakout monitoring, in HH:MM format (e.g., 10:00 AM). This defines the range end; breakout is checked afterward. Short windows (15-30 minutes) suit high-probability setups; longer windows for positional trades.

### BTST / STBT Category
For overnight strategies: BTST buys late-session expecting a gap-up; STBT sells expecting a gap-down. Always positional, it suits low-volatility closes with news catalysts, like corporate earnings or policy announcements. Use to capture 1-2% overnight moves in NSE futures/options, though gaps increase risk.

Required fields:

- **Strategy Name**  
  As in Normal, e.g., "Nifty BTST Multi-Spread."

- **Underlying Symbol**  
  As in Normal; prefer Futures for BTST to avoid options expiry complications.

- **Trading Type**  
  Always Positional, mandatory for overnight holds; no intraday option.

- **Product Type**  
  CNC, MTF, or Normal. Avoid MIS (intraday-only). CNC is for full exposure; MTF for leverage. "Normal" likely refers to standard positional trading without extras.

- **Entry Time**  
  Define entry time, typically late-session (e.g., 03:00 PM) to confirm momentum and filter false signals.

- **Next Day Square-Off Time**  
  Define square-off time for the following day, in HH:MM format (e.g., 09:30 AM). This exits on opening gaps and is adjustable for trend continuation.

After completion, click Select to proceed.

## Leg Configuration (Multiple Legs)

Configure multiple legs for the strategy, such as a combination of buying and selling calls and puts at different strikes or mixing futures with options for a complex spread (e.g., Leg 1: Buy Nifty Call, Leg 2: Sell Nifty Call, Leg 3: Buy Nifty Put, Leg 4: Sell Nifty Put, etc., for an extended Iron Condor or custom setup). The number of legs depends on the strategy’s complexity, with each leg customizable. Legs can be in the same or different segments for intricate spreads or hedges. ATM Type and Lot/Quantity are disabled (auto-calculated based on strategy/margin). This creates balanced exposure for strategies like volatility, range-bound, or directional trades.

Steps for each leg:

- **Exchange**  
  Select NSE or BSE. NSE is preferred for high liquidity (e.g., Nifty); BSE for niche stocks. This ensures compatibility with symbol availability.

- **Segment**  
  Choose Futures or Options. Futures provide linear delta-1 exposure; Options offer non-linear gamma/vega dynamics. Mixing segments enables hedges, like combining Futures with Options.

- **Symbol**  
  Search and select, e.g., NIFTY, BANKNIFTY. Ensure liquidity with open interest above 100,000 for smooth execution.

- **Contract**  
  Select from options, like weekly or monthly for options. Weekly contracts suit short-term trades.

- **Expiry**  
  Pick expiry date, e.g., current week or month. Near-term expiries leverage theta decay; longer expiries for delta-focused plays.

- **Trade Side**  
  Buy or Sell. Buy pays premium (long gamma); Sell collects premium (short theta). Use Buy low/Sell high combinations for spreads.

- **Target Condition**  
  Select Money, Points, or Percentage. Money is a fixed amount (e.g., ₹5000 profit/leg). Points is a price difference (e.g., 50 points on Nifty). Percentage is a percent of entry price (e.g., 2%). Money suits absolute targets; Percentage for scalable goals.

- **Stop Loss Condition**  
  Select Money, Points, or Percentage. Similar to Target, this manages risk, like a 1% stop loss for volatility control.

After all legs are configured, click Select.

## Advanced Strategy Parameters

Configurable settings align with simpler strategies, fine-tuning risk and execution for market conditions, such as trailing stop loss in trending markets.

Configurable fields:

- **Master Target and Master Stop Loss**  
  Combined for the entire strategy, aggregating all legs’ P&L, e.g., a Master Target of ₹10,000 net. Types are Money, Points, or Percentage. This enables holistic exits versus per-leg, preventing over-holding.

- **Square-Off by Fixed Time**  
  Enable and set Exit Before Expiry Days and Square-Off Time. Auto-exits X days pre-expiry (e.g., 1 day) at a set time to avoid illiquidity near expiry.

- **Condition Checking Time**  
  Define delay in minutes after market opens, e.g., 5 minutes. This stabilizes signals post-opening volatility.

- **Working Days**  
  Select days for execution, like Monday-Friday checkboxes. Skip holidays or low-volatility days, such as only Tuesday-Thursday.

- **Required Margin**  
  Specify margin needed, a minimum amount auto-estimated. This ensures account sufficiency and alerts on margin shortfalls.

Options available:

- **Square Off All Legs when one leg hits target/stop loss**  
  Closes the entire position when a single leg triggers, maintaining delta neutrality.

- **Trail Stop Loss to Cost on other leg’s stop loss**  
  Moves stop loss to breakeven on surviving legs, locking profits in partial hits.

- **Square Off Position on Rejection**  
  Exits if an order is rejected, like due to insufficient margin, automating error handling.

- **Allow Late Trading Prevention**  
  Blocks entries post-deadline, ensuring compliance with regulations like NSE cutoffs.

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
- Status of all legs: Shows real-time P&L, delta per leg, and alerts on breaches.  
- MTM Chart: Mark-to-Market graph tracks intraday swings across all legs.  
- Logs, P&L, margins: Execution logs timestamp orders/fills for debugging; P&L shows net gains/losses; margin details from broker API warn on low margins.  
- Order Book and Trade Book: Tracks pending and executed orders for audit trail.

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

A full trade and P&L summary is displayed, including win rate, average hold time, and ROI. This aids performance analysis for tweaks, like adjusting stop loss percentage if frequently triggered. Export for tax and compliance purposes in India.