# Custom Trade Strategy Guide

## Overview and Uses of Custom Trade Strategy

The Custom Trade strategy is a highly flexible trading framework designed to allow traders to create bespoke trading setups tailored to their specific goals in the Indian market, particularly on exchanges like NSE and BSE. This strategy supports trading on indices like Nifty 50, Bank Nifty, or individual stocks in the futures and options (F&O) or equity segments. It is ideal for traders who require granular control over capital allocation, position sizing, and risk management, enabling single-leg or multi-leg trades with customizable parameters. The strategy accommodates diverse trading styles, from intraday scalping to positional trading, and supports complex portfolio management.

Key uses include directional trading, where traders can allocate capital to buy or sell based on market signals or fundamental analysis, such as entering long positions on Nifty futures during a bullish trend. It supports hedging by combining multiple symbols or segments, like pairing equity positions with options for downside protection. Volatility plays are possible, such as trading options on Bank Nifty during high-volatility events like RBI announcements. Income generation strategies, like selling covered calls, can be customized with precise quantity distributions. The strategy also supports intraday or overnight trades (e.g., BTST/STBT) to capture short-term moves or gaps, leveraging Indian market products like MIS (Margin Intraday Square-off for leverage), CNC (Cash and Carry for positional), and MTF (Margin Trading Facility).

Advantages include full customization of capital, position size, and risk parameters, enabling precise alignment with a trader’s risk tolerance and market outlook. It supports multi-symbol trading, reducing reliance on a single asset, and integrates robust risk management tools. Risks include complexity in managing multiple symbols, time decay (theta) for options, potential margin calls for positional trades, and the need for accurate parameter setup to avoid unintended losses. Common setups include trading a basket of stocks for diversification, hedging Nifty futures with options, or executing multi-leg option spreads for volatility. Traders should backtest using historical NSE data and account for transaction costs like brokerage and STT (~0.125% on options).

## Strategy Configuration

The Custom Trade strategy requires configuring key fields to define the trading setup, capital, and symbols.

Required fields:

- **Strategy Name**  
  Enter a unique name to identify the strategy. A descriptive name like "Nifty Diversified Portfolio" aids in tracking within "My Strategies." Keep it concise (up to 50 characters) and include key elements like underlying or trade type. Duplicates are not allowed to prevent conflicts.

- **Capital Required**  
  Specify the total capital allocated to the strategy (e.g., ₹5,00,000). This sets the budget for all positions, ensuring trades stay within financial limits and align with account size.

- **Master Stop Loss and Target**  
  Define the overall loss limit and profit target for the strategy, aggregating all positions’ P&L (e.g., Master Target of ₹20,000 net). Types are Money (fixed amount, e.g., ₹10,000), Points (price difference, e.g., 100 points on Nifty), or Percentage (percent of capital, e.g., 4%). This enables holistic exits, preventing over-holding.

- **Maximum Position**  
  Set the maximum number of open positions or legs (e.g., 5 symbols or legs). This limits exposure, ensuring the strategy doesn’t over-leverage or become too complex to manage.

- **Capital Allocation**  
  Define how capital is distributed across symbols or legs (e.g., 40% to Nifty futures, 30% to Reliance options, 30% to Bank Nifty options). This allows precise control over risk and exposure per asset, optimizing diversification.

- **Exchange**  
  Select NSE or BSE. NSE is preferred for high liquidity (e.g., Nifty, Bank Nifty); BSE for niche stocks. This ensures compatibility with symbol availability.

- **Trading Type**  
  Select Intraday or Positional. Intraday squares off the same day (auto at square-off time); Positional holds overnight or multiple days. Intraday suits volatile sessions, while Positional is for multi-day trends. Positional trades in India require higher margins but bypass intraday leverage limits.

- **Product Type**  
  Choose MIS, CNC, or MTF. MIS (Margin Intraday Square-off) provides high leverage (up to 5x) for day trades with auto square-off, requiring low margin (1/5th of positional). CNC (Cash and Carry) is for full delivery in positional trades, requiring 100% of the value with no leverage. MTF (Margin Trading Facility) offers 4x leverage for positional trades (up to 1 year) with interest charged and 25% initial margin. Select based on risk tolerance—MIS for quick profits, CNC for long holds.

- **Symbols**  
  Search and select symbols (e.g., NIFTY, RELIANCE, BANKNIFTY). Supports multiple symbols for diversification or hedging, ensuring liquidity with open interest above 100,000 for F&O or high trading volume for equities.

- **Quantity Distribution**  
  Define the number of lots or units per symbol (e.g., 50 Nifty futures, 100 Reliance shares). This allows precise position sizing, aligning with capital allocation and risk goals.

## Target and Stop Loss Parameters

Set risk management parameters for the strategy or individual positions.

- **Conditions**: Define Master Target and Stop Loss in Money (e.g., ₹10,000), Points (e.g., 50 points), or Percentage (e.g., 2% of capital). Money suits fixed goals; Percentage for scalable targets. These apply to the net P&L across all positions.

- **Trail Stop Loss**: Enable trailing stop to lock in profits as prices move favorably. Specify trigger and trail amount (e.g., trail by 20 points after a 50-point gain). This is ideal for trending markets to maximize gains while limiting losses.

## Advanced Tab

Additional settings to fine-tune strategy execution and market conditions.

- **Working Days**  
  Select days for execution, like Monday-Friday checkboxes. Skip holidays or low-volatility days, such as only Tuesday-Thursday, to align with market activity.

- **Exit Rules**  
  Define conditions for exiting positions, such as auto square-off before market close (e.g., 03:15 PM for NSE equity) for intraday trades or specific P&L thresholds for positional trades. This ensures controlled exits, minimizing overnight or gap risks.

- **Required Margin**  
  Specify margin needed, broken down by Stock Intraday % (e.g., 20% for MIS), Positional % (e.g., 100% for CNC), and F&O % (e.g., 10-20% for options/futures). Auto-estimated based on symbols and quantities, ensuring account sufficiency and alerting on shortfalls.

- **Additional Features**:  
  - **Square Off on Single Leg Hit**: Closes all positions when one symbol or leg hits its target or stop loss, maintaining portfolio balance.  
  - **Square Off on Rejection**: Exits if an order is rejected, like due to insufficient margin, automating error handling.

## Deployment

- **Saving**: Click Save to store the strategy configuration in "My Strategies." This allows editing or cloning for future use.

- **Deploying**:  
  1. Go to My Strategies.  
  2. Select the created strategy.  
  3. Open the three-dot menu and choose Deploy.  
  4. Select deployment mode:  
     - Paper Trading: Simulated execution with no real money, used for backtesting live conditions.  
     - Live Trading: Real-market trades, used after validation.  
  5. Select Order Execution Type:  
     - Market Order: Executes at current price; fast but with slippage risk, suitable for volatile markets.  
     - Limit Order: Executes at a specified price; may not fill, ideal for precise entries.  
     - Pseudo Order: Simulated for testing, used for dry runs.  
  6. Click Deploy.

## Monitoring

Access the Terminal Section → Live Trading or Paper Trading tab to monitor the strategy.

Monitor:  
- **Symbol Status**: Shows real-time P&L, delta per symbol or leg, and alerts on target/stop breaches.  
- **MTM Chart**: Mark-to-Market graph tracks intraday swings across all positions.  
- **Logs, P&L, Margins**: Execution logs timestamp orders/fills for debugging; P&L shows net gains/losses; margin details from broker API warn on low margins.  
- **Order Book and Trade Book**: Tracks pending and executed orders for audit trail.

User actions:  
- **View and Manage Symbols**: Monitor individual symbol performance and adjust quantities or exits.  
- **Execute Buy/Sell**: Manually trigger buy or sell orders for specific symbols, overriding automated execution if needed.  
- **Start**: Initiates monitoring and trading.  
- **Pause**: Halts new entries while existing positions run.  
- **Square Off**: Manually exits all positions.  
- **Match Position**: Aligns with manual trades or external positions.  
- **Refresh**: Updates data to reflect latest market conditions.

## Strategy Completion

The strategy ends when:  
- **Exit Rules** are triggered (e.g., market close time for intraday).  
- **Master Target or Stop Loss** is hit.  
- **User stops it manually**.

A full trade and P&L summary is displayed, including win rate, average hold time, and ROI. This aids performance analysis for tweaks, like adjusting stop loss percentage or capital allocation if targets are frequently missed. Export for tax and compliance purposes in India, ensuring accurate reporting of brokerage and STT.