# Indicator Strategy Guide

## Overview and Uses of Indicator Strategy

The Indicator Strategy is a trading framework designed to execute trades based on technical indicators, enabling automated decision-making for single-leg trades in the Indian market, particularly on exchanges like NSE and BSE. It is tailored for indices like Nifty 50, Bank Nifty, or individual stocks in the futures and options (F&O) or equity segments. This strategy leverages popular technical indicators such as Super Trend, RSI, and MACD to generate buy or sell signals, making it ideal for traders who rely on technical analysis for market timing. It supports both intraday and positional trading, aligning with Indian market products like MIS (Margin Intraday Square-off for leverage), CNC (Cash and Carry for positional), and MTF (Margin Trading Facility).

Key uses include directional trading, where trades are triggered by indicator signals, such as buying Nifty futures on a Super Trend bullish crossover or selling Bank Nifty options on an RSI overbought signal. It supports hedging by allowing traders to trade options or futures based on indicator-driven signals to protect other positions. The strategy is effective for volatility plays, like entering call options when MACD signals a bullish trend during high-volatility events (e.g., earnings season). It is also suitable for intraday scalping or overnight trades like BTST (Buy Today, Sell Tomorrow) or STBT (Sell Today, Buy Tomorrow) to capture short-term moves or gaps driven by technical setups.

Advantages include automation of trading decisions based on reliable technical indicators, reducing emotional bias, and precise risk management through target and stop loss settings. The strategy is flexible across time frames and chart types, accommodating various trading styles. Risks include false signals from indicators in choppy markets, time decay (theta) for options, and margin calls for positional trades. Common setups include trading Nifty futures on Super Trend signals, buying calls on RSI bullish crossovers, or selling puts on MACD support confirmations. Traders should backtest indicator parameters using historical NSE data and account for transaction costs like brokerage and STT (~0.125% on options).

## Main Settings

The Indicator Strategy requires configuring key fields to define the trading setup and execution parameters.

- **Strategy Name**  
  Enter a unique name to identify the strategy. A descriptive name like "Nifty Super Trend Trade" aids in tracking within "My Strategies." Keep it concise (up to 50 characters) and include key elements like underlying or indicator type. Duplicates are not allowed to prevent conflicts.

- **Trading Type**  
  Select Intraday or Positional. Intraday squares off the same day (auto at square-off time); Positional holds overnight or multiple days. Intraday suits volatile sessions, while Positional is for multi-day trends. Positional trades in India require higher margins but bypass intraday leverage limits.

- **Required Margin**  
  Specify the margin needed for the strategy, auto-estimated based on the symbol and quantity (e.g., ₹50,000 for Nifty futures). This ensures account sufficiency and alerts on margin shortfalls, critical for F&O trades.

- **Entry Order Product**  
  Choose the product type for entry orders: MIS, CNC, or MTF. MIS (Margin Intraday Square-off) provides high leverage (up to 5x) for day trades with auto square-off, requiring low margin (1/5th of positional). CNC (Cash and Carry) is for full delivery in positional trades, requiring 100% of the value with no leverage. MTF (Margin Trading Facility) offers 4x leverage for positional trades (up to 1 year) with interest charged and 25% initial margin. Select based on entry strategy, e.g., MIS for intraday scalping.

- **Exit Order Product**  
  Choose the product type for exit orders: MIS, CNC, or MTF. This may differ from entry (e.g., enter with MIS for leverage, exit with CNC for delivery). Align with risk tolerance and exit timing, ensuring compliance with margin requirements.

## Legs Configuration (Single Leg)

The strategy supports a single-leg setup, focusing on one instrument per trade based on indicator signals.

- **Symbol Details**:  
  - **Exchange**: Select NSE or BSE. NSE is preferred for high liquidity (e.g., Nifty); BSE for niche stocks.  
  - **Segment**: Choose Futures, Options, or Equity. Futures provide linear delta-1 exposure; Options offer non-linear gamma/vega dynamics; Equity for cash market trades.  
  - **Symbol**: Search and select, e.g., NIFTY, BANKNIFTY, RELIANCE. Ensure liquidity with open interest above 100,000 for F&O or high volume for equities.  
  - **Contract**: Select from options, like weekly or monthly for options. Weekly contracts suit short-term trades.  
  - **Expiry**: Pick expiry date, e.g., current week or month. Near-term expiries leverage theta decay; longer for delta-focused plays.  
  - **ATM**: Select At-The-Money (ATM) or specify strike price. ATM options have high liquidity and balanced delta.  
  - **Option Type**: Select Call or Put. Calls for bullish signals; Puts for bearish or hedging.

- **Lot/Quantity**  
  Define the number of lots or units (e.g., 50 Nifty futures, 100 Reliance shares). This allows precise position sizing based on capital and risk tolerance.

- **Target and Stop Loss**  
  Define per-leg profit target and loss limit. Types are Money (e.g., ₹2000), Points (e.g., 20 points), or Percentage (e.g., 1.5% of entry). Money suits fixed goals; Percentage for scalable targets. This manages risk, like setting a tight stop for volatile signals.

## Entry Conditions

Configure conditions to trigger trades based on technical indicators and market parameters.

- **Chart Type**  
  Select the chart type, e.g., Candlestick, Heikin-Ashi, or Line. Candlestick is standard for most indicators; Heikin-Ashi smooths trends for clearer signals. Align with indicator compatibility.

- **Time Frame**  
  Choose the chart time frame, e.g., 1-minute, 5-minute, 15-minute, 1-hour, or daily. Shorter time frames (1-15 min) suit intraday; longer (1-hour, daily) for positional. Match with indicator sensitivity, e.g., 5-minute for scalping with RSI.

- **Signal**  
  Select Buy or Sell. Buy triggers on bullish signals (e.g., Super Trend crossover above price); Sell on bearish signals (e.g., MACD bearish crossover). Signals are driven by selected indicators.

- **Underlying Type**  
  Specify the asset for signal generation (e.g., NIFTY for index options, RELIANCE for equity). This ensures indicators analyze the correct underlying, critical for accurate signals.

- **Entry Time**  
  Set the time to start monitoring signals, in HH:MM format (e.g., 09:20 AM post-opening). This delays entry to avoid opening volatility, aligning with indicator reliability.

- **Working Days**  
  Select days for execution, like Monday-Friday checkboxes. Skip holidays or low-volatility days, such as only Tuesday-Thursday, to align with signal reliability.

- **Indicators**:  
  Configure one or more indicators to generate signals:  
  - **Super Trend**: Trend-following indicator based on ATR (Average True Range). Triggers Buy on price crossing above Super Trend line; Sell on crossing below. Set parameters like period (e.g., 10) and multiplier (e.g., 3). Ideal for trending markets.  
  - **RSI (Relative Strength Index)**: Momentum oscillator (0-100). Triggers Buy on crossing above 30 (oversold); Sell on crossing below 70 (overbought). Set period (e.g., 14). Suits range-bound markets.  
  - **MACD (Moving Average Convergence Divergence)**: Trend and momentum indicator. Triggers Buy on MACD line crossing above Signal line; Sell on crossing below. Set fast EMA (e.g., 12), slow EMA (e.g., 26), and signal line (e.g., 9). Effective for trend reversals.  
  Combine indicators for confirmation, e.g., Super Trend + RSI for robust signals.

## Exit Conditions

Configure conditions to exit the trade, ensuring controlled risk and profit-taking.

- **Square-Off Time**  
  Set the time to automatically square off positions, in HH:MM format (e.g., 03:15 PM for NSE equity close). This ensures exit before market close for intraday trades, preventing overnight risks.

- **Master Target**  
  Define the overall profit target for the strategy, aggregating P&L (e.g., ₹5000 net). Types are Money, Points, or Percentage. This triggers exit when the target is achieved, locking in profits.

- **Master Stop Loss**  
  Define the overall loss limit for the strategy, aggregating P&L (e.g., ₹3000 loss). Types are Money, Points, or Percentage. This triggers exit to limit losses, critical for risk management.

## Deployment

- **Saving**: Click Save to store the strategy configuration in "My Strategies." This allows editing or cloning for future use.

- **Deploying**:  
  1. Go to My Strategies.  
  2. Select the created strategy.  
  3. Open the three-dot menu and choose Deploy.  
  4. Select deployment mode:  
     - Paper Trading: Simulated execution with no real money, used for backtesting indicator signals in live conditions.  
     - Live Trading: Real-market trades, used after validation.  
  5. Select Order Execution Type:  
     - Market Order: Executes at current price; fast but with slippage risk, suitable for volatile signals.  
     - Limit Order: Executes at a specified price; may not fill, ideal for precise signal-based entries.  
     - Pseudo Order: Simulated for testing, used for dry runs.  
  6. Click Deploy.

## Monitoring

Access the Terminal Section → Live Trading or Paper Trading tab to monitor the strategy.

Monitor:  
- **Leg Status**: Shows real-time P&L, delta for the single leg, and alerts on target/stop breaches.  
- **MTM Chart**: Mark-to-Market graph tracks intraday swings for the position.  
- **Logs, P&L, Margins**: Execution logs timestamp orders/fills for debugging; P&L shows net gains/losses; margin details from broker API warn on low margins.  
- **Order Book and Trade Book**: Tracks pending and executed orders for audit trail.

User actions:  
- **Start**: Initiates monitoring and signal-based trading.  
- **Pause**: Halts new entries while existing positions run.  
- **Square Off**: Manually exits the position.  
- **Match Position**: Aligns with manual trades or external positions.  
- **Refresh**: Updates data to reflect latest market conditions.

## Strategy Completion

The strategy ends when:  
- **Square-Off Time** is reached (for intraday).  
- **Master Target or Stop Loss** is hit.  
- **User stops it manually**.

A full trade and P&L summary is displayed, including win rate, average hold time, and ROI. This aids performance analysis for tweaks, like adjusting indicator parameters (e.g., RSI period) or stop loss if signals are unreliable. Export for tax and compliance purposes in India, ensuring accurate reporting of brokerage and STT.