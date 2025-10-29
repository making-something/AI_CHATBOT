# MarketMaya User Guide

*This document is a conceptual user guide based on publicly available information about the MarketMaya platform. Specific features, screenshots, and step-by-step instructions are illustrative and may not reflect the exact live application.*

## 1. Introduction

### What MarketMaya is

MarketMaya is a comprehensive AI-driven algorithmic trading platform designed to empower traders with advanced tools for strategy development, backtesting, and automated trade execution. It provides a robust terminal that integrates with multiple brokers and global exchanges, allowing users to trade across various market segments, including stocks, commodities, futures, forex, and crypto.

The platform is built to cater to a diverse user base, from new traders seeking to practice risk-free with paper trading to seasoned professionals looking to automate and optimize complex strategies.

### Target Audience

- **Retail Traders & Investors**: Individuals who want to leverage algorithmic strategies without needing to write code.
- **Algo Developers**: Users who want to design, test, and deploy sophisticated trading algorithms.
- **Admins**: For brokerage partners or institutional users who manage multiple accounts and require a centralized terminal.

### Key Value

MarketMaya provides a distinct value proposition by combining the precision of algorithmic trading with the flexibility of manual control. Its key benefits include:

- **Automation**: Execute trades automatically based on predefined rules, eliminating emotional bias and human error.
- **Risk Management**: Implement built-in risk controls like stop-loss and daily loss limits.
- **Backtesting**: Validate and refine strategies using historical market data.
- **Community**: Learn from and follow the strategies of top-performing traders.
- **Low Latency**: Experience ultra-fast trade execution through optimized, high-speed servers.

## 2. Getting Started

### System Requirements

MarketMaya can be accessed by both:
- **Mobile app**:
  - Android: https://play.google.com/store/apps/details?id=com.multiicon.marketmaya&hl=en_IN
  - iOS: https://apps.apple.com/in/app/market-maya-stock-assistant/id6468196804
- **Website**: https://marketmaya.com/

### Sign-up / Login Process

To access MarketMaya, you must first create an account.

**Step 1**: Navigate to the MarketMaya Start Trading / Login page. Signing options include Google account, Apple account and also by email.

**Step 2**: Click the "Sign Up" or "Create an Account" button as per your wish.

**Step 3**: Enter your email address and create a secure password.

**Step 4**: Follow the on-screen prompts to complete the registration. Thus, you may enter your whatsapp number to verify it.

Once your account is created, you can log in by entering your registered email and password on the login page.

### Basic Navigation of the Dashboard

Upon logging in, you will be directed to the main dashboard. This serves as your central hub for all trading activities.

- **Account Balance**: Located at the top of the dashboard, this panel displays your current / available funds ie., point balance.
- **A quick view**: To see SENSEX, NIFTY 50 and NIFTY BANK DATA. Most probably will be editable in the future updates.
- **Connect trading account**: Allows you to map your trading accounts from 107+ associate brokers to begin your trading journey.
- **Options to create a new trading account** if required, from MarketMaya's top associate brokers.

## 3. Navigation & Layout

### Main Menu [Home]

Located on the left column menu. It has the following sub menus for the user:

The main menu is located on the left side of the screen, providing quick access to all key modules.

- **Home**: Returns you to the main overview [home].
- **Terminal** 
TERMINAL CHART:-

    Market Watch / Portfolio

        Allows the user to add and track instruments such as stocks, indices, futures, options, commodities, or currencies.
        Multiple watchlists can be created to separate instruments (for example, equities, options, commodities).
        Real-time streaming quotes update automatically, showing live prices and market changes.
        Instruments can be sorted based on price, percentage change, trading volume, or open interest.
        A search bar is available to find and add any instrument instantly.

    Charting Section

        Central part of the terminal where price movements are displayed visually.
        Provides multiple chart types such as candlestick, bar, line, Heikin Ashi, and Renko.
        Supports different timeframes, from seconds up to monthly views.
        Includes drawing tools like trendlines, Fibonacci retracements, shapes, and annotations.
        Layouts and chart preferences can be saved for future sessions.

    Indicators and Studies

        Indicators are used to analyze price action and market trends.
        Categories available include:
            - Trend Indicators (Moving Averages, MACD).
            - Momentum Indicators (RSI, Stochastic).
            - Volatility Indicators (Bollinger Bands, ATR).
            - Volume Indicators (VWAP, OBV).
        Multiple indicators can be applied together.
        Each indicator can be customized with parameters.

    Order Placement

        Orders can be placed instantly using Buy and Sell buttons.
        Supported order types:
            - Market Order – executes immediately at current price.
            - Limit Order – executes at the specified price or better.
            - Stop Loss (SL) – triggers at a set price to limit loss.
            - Stop Loss Market (SL-M) – executes a market order when stop price is reached.
            - Bracket Order (BO) – places target and stop loss together.
            - Cover Order (CO) – mandatory stop loss order.
            - Good Till Triggered (GTT) – remains valid until condition is met.
        Orders can be customized with quantity, price, and validity.
        Orders can also be placed directly from the chart.

    Positions and Holdings

        Shows all active positions with net quantity, entry price, current market price, and MTM profit/loss.
        Delivery holdings are shown separately for long-term investments.
        P&L is displayed as realized and unrealized.
        Complete margin details are shown: balance, margin used, and free margin.

    Order Book and Trade Book

        Order Book records all orders whether pending, executed, cancelled, or rejected.
        Pending orders can be modified or cancelled directly.
        Trade Book shows executed trades with time, quantity, and price.
        Both records can be exported.

    Reports and P&L

        Provides profit and loss details at day level or strategy level.
        Shows brokerage, taxes, and fees.
        Reports can be downloaded for accounting or tax purposes.

    Options Trading Tools

        Option chain shows strikes, premiums, open interest, implied volatility, and Greeks.
        Multi-leg strategies such as straddles, strangles, spreads, and condors can be created.
        Payoff graphs show potential profits and losses before execution.
        Orders for multiple option legs can be executed together.

    Risk Management Features

        Margin calculator shows required capital before trades.
        Targets and stop losses can be set per leg or for the whole strategy.
        Positions are squared-off at defined times to avoid overnight risk.
        Alerts notify when margins are insufficient or losses exceed limits.

    Advanced Features

        Algo trading supported via APIs for automated execution.
        Backtesting available with historical data.
        Paper trading mode for practice.
        Alerts for prices, indicators, or news events.
        Hotkeys for instant order execution.

    Customization

        Interface available in dark and light themes.
        Multiple chart layouts supported (single, dual, four charts).
        Custom templates with indicators and timeframes can be created.
        Personalized watchlists and saved settings ensure quick access.

    Market Data Feeds

        Level 1 data: last traded price, bid, ask, and volume.
        Level 2 data: market depth with buyers and sellers.
        Sector and index performance provided for wider analysis.

    Terminal Tabs

        Dashboard – overview of portfolio and P&L.
        Orders – manage pending and completed orders.
        Funds – add, withdraw, or track margins.
        Reports – view trade history and analysis.
        Settings – manage user preferences, profiles, and API configurations.

    Additional Tools

        Integrated news feed for local and global updates.
        Economic calendar with key events.
        Stock screeners for top gainers, losers, or volume.
        Heatmaps for sector and index performance.
        Sentiment analysis and trade suggestions available on advanced platforms.

- **Algo Terminal**

ALGO TERMINAL:-

    Overview

        The terminal section provides a detailed summary of deployed strategies and trades.
        It acts as the control center where the user can manage all types of trades and strategies.
        Whenever a user deploys any strategy, they must click the Start button again to reconfirm execution before trades go live.

    Main Options Available

        Summary
            Displays all deployed strategies and baskets in one place for a consolidated view.

        Live Trading
            Shows and manages all strategies currently deployed in live markets with real funds.

        Paper Trading
            Displays and manages strategies deployed in simulated trading with virtual money.

        Baskets
            Provides management tools for all created and deployed basket strategies.

    Strategy Controls

        Start, Pause, Square Off, Reset, Restart, Match Position, and Refresh options are available.

        Start Strategy (Live/Paper)
            Allows the user to start execution of the selected strategy.
            Users can also monitor strategy logs to confirm whether orders have been sent to the broker server or successfully placed.

    Trading Error Handling

        Errors related to strategies are displayed in logs.
        Examples of trading errors include:
            - Margin shortfall error.
            - API token expiry error.
            - Product type mismatch error.
            - Rejections from the broker server.

    Strategy Details Section

        MTM Chart
            Displays the real-time Mark-to-Market chart showing profit and loss.

        Legs
            Shows detailed positions of all active legs in the strategy.

        Trades
            Lists executed trades with complete details.

        Parameters
            Displays configured strategy parameters such as entry, exit, and risk settings.

        Trading Error
            Lists trade rejections or errors during execution.

        Logs
            Provides complete details of trading activities including order times, deployment status, execution errors, and daily trade actions.

    MTM TP-SL (Target & Stop Loss Management)

        Users can set combined target and stop loss (money-wise) on all running strategies.
        After setting values, the user must click Enable and then Save to apply changes.

    Global Controls

        Start All
            Starts all deployed strategies simultaneously.

        Square Off All
            Squares off all deployed strategies at once.

    Net Position Section

        Displays the combined net position of both live and paper trading strategies.
        Includes a search option to find particular symbols.
        Includes a refresh button to update all data.

    Order Book

        Shows all orders with status: pending, executed, cancelled, or rejected.
        Users can filter by strategies, symbols, strategy type, and date.
        Apply button finalizes filter selection.
        A search bar allows quick order lookup.

    Trade Book

        Displays all completed trades.
        Includes filtering by strategy, symbol, type, and date.
        Apply button finalizes filter selection.
        A search bar allows quick lookup of trades.

    Terminal Logs

        Provides detailed logs of all strategies and trades across the terminal.
        Maintains data such as order execution times, deployment status times, execution errors, and the number of strategies deployed.
        Includes multiple filters for strategy, date, and strategy type.
        Apply button finalizes filter selection.
        A search bar allows quick lookup of logs.

    Broker Margin Section

        Displays broker margin details directly inside the terminal.
        Types of margin displayed:
            - Balance – Total funds available.
            - Utilized Margin – Funds currently locked in running trades.
            - Free Margin – Available funds left for new trades.


- **Reports**


- **Settings**

### Account

**Location in Navigation**: Go to Settings (left sidebar) → Select Account.

**Purpose**: The Account section allows you to view, update, and verify your account details. Keeping this information accurate and verified ensures smooth access to trading features and notifications.

#### Features & Fields

**Map Trading Account**
- Button to link your broker's trading account with MarketMaya.
- This connection is required for executing live trades.

**Name**
- Displays the registered account name. Editable if you need to update team/user information.

**Country Code & Contact Numbers**
- **Country Code**: Select your country code (e.g., +91 for India).
- **WhatsApp Number**: Add and verify your WhatsApp number to receive notifications.
  - Status shows as Not Verified / Verified.
  - Click Verify Now to complete verification.
- **Contact Number**: Enter your primary contact phone number.

**Email**
- Displays the registered email address.
- Status shows as Verified once confirmed.
- Used for login, password recovery, and important notifications.

**City**
- Dropdown to select your city and location.
- Ensures correct localization and compliance for brokerage services.

**Address**
- Enter your full residential or business address (optional but recommended).

**Save Button**
- After making changes, click Save to update your details.
- Updates are effective immediately.

#### Best Practices
- Always verify WhatsApp & email to ensure you receive timely trade alerts and account notifications.
- Use an active trading contact number (preferably the one linked with your broker).
- Keep your address and city details updated for compliance and KYC purposes.

### Change Password

Allows you to change the current password.

### Trading Server

**Location**: Settings → Trading Server

**Purpose**: The Trading Server section allows you to choose between Normal Execution and Ultra-Fast Execution modes for your trading activity. The difference lies in how trade requests are processed and the speed of execution.

#### Execution Options

**1. Normal Execution**
- Trade requests follow a sequential process. When multiple clients request trades at the same time, they enter a queue before reaching the algo server, and then move to the broker server for execution. While reliable, this can lead to more slippages and slightly slower execution compared to the ultra-fast option.

**Charges (Normal Execution)**:
- Per live order charge: 1 Point
- Per paper order charge: 0.25 Points

**Action Button**: Orange Activate button available if not already active.

**2. Ultra-Fast Execution**
- Trade requests are sent directly to a high-speed algo server without queuing. Connects seamlessly to the broker server for faster execution. Designed to minimize slippages and maximize efficiency.

**Charges (Ultra-Fast Execution)**:
- Per live order charge: 3 Points
- Per paper order charge: 0.75 Points

**Status Button**: Grey Activated button indicates that this option is currently active.

#### Additional Information

**Why choose an Ultra-Fast Execution server?**
- High-end Algo Server
- Queue-less & fast trade execution
- Less Slippages
- Seamless Connectivity

### Notifications

**Location**: Settings → Notification

**Purpose**: The Notification settings allow users to manage how they receive alerts and updates about their trading activity. Alerts can be sent through WhatsApp or Email, depending on user preferences. These notifications help traders stay informed about important account and strategy events without needing to be logged in continuously. Note that this service shall cost you 100 points per month.

#### WhatsApp Notifications

Users can enable or disable the following notifications through WhatsApp:

- **Broker account login status**: The system generates an alert whenever there is a change in the broker account login status.
- **Trade rejection alert**: Every time a trade is rejected, the system sends an alert with the relevant rejection details.
- **Strategy wise position alert**: Notifications are generated when a strategy successfully takes a position.
- **Strategy result alert on square-off**: Alerts are triggered when a strategy closes (square-off) due to take profit, stop loss, or manual intervention.

Each option can be toggled on or off using the switch located to the right of the setting.

#### Email Notifications

Similar to WhatsApp, notifications can also be delivered via email. Available options include:

- **Broker account login status**: An email is sent when the login status of the broker account changes.
- **Trade rejection alert**: An email notification with rejection details is sent for every rejected trade.
- **Strategy wise position alert**: The system emails the user when a strategy takes a position successfully.
- **Strategy result alert on square-off**: Email notifications are sent when a strategy is closed by take profit, stop loss, or manual square-off.
- **Daily trading summary report (EOD)**: At the end of each day, the system emails a summary of trading activity.

#### Actions

Once the desired notifications are selected, the settings must be saved using the "Save" button at the bottom right. At the top of the screen, there is also an "Activate" button that enables the notification service as a whole, as mentioned above.

### Help

It contains video help tutorials like:
- Introduction of Market Maya AI Algo Trading Terminal
- How to Build your Own Strategy
- Discover the Educational Community
- How to Map Trading Account
- How to Top-Up your Wallet Balance
- How to Build, Backtest & Deploy Basket

### Right Hand Side Column Menu




**Baskets**: A basket is a group of trades or strategies executed together in one action. It allows traders to manage multiple positions at once, making complex strategies faster and more efficient to place. Baskets can also be compared to measure performance, risk, and drawdowns before going live.

**Templates**: Templates are a collection of pre-built, ready-to-use trading strategies. These provide a starting point for new users or a quick solution for traders looking to implement common strategies without having to build them from scratch.

Templates
    Bearish Call Spread

        Category: 2 Leg Options Strategy
        Underlying: Nifty Bank
        Trading Type: Intraday
        Required Margin: 35K
        Time Window: 09:30 – 15:00
        Explanation:
            A Bearish Call Spread involves selling a call option at a lower strike and buying another call option at a higher strike, both with the same expiry.
            Used when: Moderately bearish outlook.
            Risk: Limited (difference between strikes minus premium received).
            Reward: Limited to premium collected.

    Bearish Put Spread

        Category: 2 Leg Options Strategy
        Underlying: Nifty Bank
        Trading Type: Intraday
        Required Margin: 35K
        Time Window: 09:30 – 15:00
        Explanation:
            A Bearish Put Spread involves buying a put option at a higher strike and selling a put option at a lower strike, both with the same expiry.
            Used when: Moderately bearish outlook.
            Risk: Limited (net premium paid).
            Reward: Limited (difference between strikes minus premium paid).

    Bullish Call Spread

        Category: 2 Leg Options Strategy
        Underlying: Nifty Bank
        Trading Type: Intraday
        Required Margin: 35K
        Time Window: 09:30 – 15:00
        Explanation:
            A Bullish Call Spread involves buying a call option at a lower strike and selling another call option at a higher strike, both with the same expiry.
            Used when: Moderately bullish outlook.
            Risk: Limited (net debit).
            Reward: Limited (difference between strikes minus cost).

    Bullish Put Spread

        Category: 2 Leg Options Strategy
        Underlying: Nifty Bank
        Trading Type: Intraday
        Required Margin: 35K
        Time Window: 09:30 – 15:00
        Explanation:
            A Bullish Put Spread involves selling a put option at a lower strike and buying another put option at a higher strike, both with the same expiry.
            Used when: Moderately bullish outlook.
            Risk: Limited (difference between strikes minus premium received).
            Reward: Limited to premium collected.

    Collar

        Category: 3 Leg Options Strategy
        Underlying: Nifty Bank
        Trading Type: Intraday
        Required Margin: 40K
        Time Window: 09:30 – 15:00
        Explanation:
            A Collar involves holding a long stock position, buying a protective put, and selling a call option to reduce cost.
            Used when: Mildly bullish outlook or risk mitigation.
            Risk: Limited to difference between stock price and put strike minus premium received.
            Reward: Limited to premium collected plus stock appreciation within strike range.

    Double Butterfly

        Category: 4 Leg Options Strategy
        Underlying: Nifty Bank
        Trading Type: Intraday
        Required Margin: 45K
        Time Window: 09:30 – 15:00
        Explanation:
            A Double Butterfly combines two butterfly spreads at different strikes to profit from minimal movement within the range.
            Used when: Expecting low volatility in underlying.
            Risk: Limited to net premium paid.
            Reward: Limited to maximum profit of spread structure.

    IRON BUTTERFLY

        Category: 4 Leg Options Strategy
        Underlying: Nifty Bank
        Trading Type: Intraday
        Required Margin: 50K
        Time Window: 09:30 – 15:00
        Explanation:
            An Iron Butterfly combines a short straddle with protective wings, selling ATM call and put and buying OTM call and put.
            Used when: Expecting low volatility.
            Risk: Limited (difference between strikes minus net premium received).
            Reward: Limited to net premium received.

    IRON CONDOR

        Category: 4 Leg Options Strategy
        Underlying: Nifty Bank
        Trading Type: Intraday
        Required Margin: 50K
        Time Window: 09:30 – 15:00
        Explanation:
            An Iron Condor involves selling a bull put spread and a bear call spread, profiting from low volatility within a range.
            Used when: Expecting low volatility.
            Risk: Limited (difference between strikes minus premium received).
            Reward: Limited to net premium received.

    Long Box Conversion

        Category: 4 Leg Options Strategy
        Underlying: Nifty Bank
        Trading Type: Intraday
        Required Margin: 55K
        Time Window: 09:30 – 15:00
        Explanation:
            A Long Box Conversion is created by buying a call and selling a put at the same strike while simultaneously selling a call and buying a put at a higher strike.
            Used when: Arbitrage or hedging strategies.
            Risk: Limited (small premium differences).
            Reward: Limited (premium arbitrage gain).

    Long Call

        Category: 1 Leg Options Strategy
        Underlying: Nifty Bank
        Trading Type: Intraday
        Required Margin: 20K
        Time Window: 09:30 – 15:00
        Explanation:
            A Long Call involves buying a call option to profit from upside movement in the underlying.
            Used when: Bullish outlook.
            Risk: Limited to premium paid.
            Reward: Unlimited potential.

    Long Call Butterfly

        Category: 3 Leg Options Strategy
        Underlying: Nifty Bank
        Trading Type: Intraday
        Required Margin: 35K
        Time Window: 09:30 – 15:00
        Explanation:
            A Long Call Butterfly combines buying one ITM call, selling two ATM calls, and buying one OTM call to profit from minimal movement around ATM strike.
            Used when: Expecting minimal movement in underlying.
            Risk: Limited to net premium paid.
            Reward: Limited to maximum spread profit.

    Long Combo

        Category: 2 Leg Options Strategy
        Underlying: Nifty Bank
        Trading Type: Intraday
        Required Margin: 35K
        Time Window: 09:30 – 15:00
        Explanation:
            A Long Combo involves buying a call and buying a put at different strikes to create a long strangle for volatility play.
            Used when: Expecting large movement in either direction.
            Risk: Limited to total premium paid.
            Reward: Unlimited.

    Long Put

        Category: 1 Leg Options Strategy
        Underlying: Nifty Bank
        Trading Type: Intraday
        Required Margin: 20K
        Time Window: 09:30 – 15:00
        Explanation:
            A Long Put involves buying a put option to profit from downside movement in the underlying.
            Used when: Bearish outlook.
            Risk: Limited to premium paid.
            Reward: Substantial profit if underlying declines.

    Long Straddle

        Category: 2 Leg Options Strategy
        Underlying: Nifty Bank
        Trading Type: Intraday
        Required Margin: 35K
        Time Window: 09:30 – 15:00
        Explanation:
            A Long Straddle involves buying ATM call and put options with same strike and expiry to profit from large movement in either direction.
            Used when: Expecting high volatility.
            Risk: Limited to total premium paid.
            Reward: Unlimited in either direction.

    Long Strangle

        Category: 2 Leg Options Strategy
        Underlying: Nifty Bank
        Trading Type: Intraday
        Required Margin: 30K
        Time Window: 09:30 – 15:00
        Explanation:
            A Long Strangle involves buying OTM call and put options to profit from large movement in either direction.
            Used when: Expecting high volatility.
            Risk: Limited to premium paid.
            Reward: Unlimited in either direction.

    RELIANCE Scalping

        Category: Stock Intraday Strategy
        Underlying: RELIANCE
        Trading Type: Intraday
        Required Margin: 15K
        Time Window: 09:30 – 15:00
        Explanation:
            Scalping strategy on RELIANCE stock involves multiple small trades to capture tiny price movements.
            Used when: Quick profit opportunities during intraday session.
            Risk: Limited to margin used for trades.
            Reward: Small but frequent profits.

    Short Box Conversion

        Category: 4 Leg Options Strategy
        Underlying: Nifty Bank
        Trading Type: Intraday
        Required Margin: 55K
        Time Window: 09:30 – 15:00
        Explanation:
            A Short Box Conversion is the opposite of a Long Box and is used to benefit from premium decay or arbitrage.
            Used when: Arbitrage opportunity is detected.
            Risk: Limited to small premium differences.
            Reward: Limited to premium arbitrage gain.

    Short Call

        Category: 1 Leg Options Strategy
        Underlying: Nifty Bank
        Trading Type: Intraday
        Required Margin: 25K
        Time Window: 09:30 – 15:00
        Explanation:
            Selling a call option to earn premium when expecting limited upward movement.
            Used when: Neutral to bearish outlook.
            Risk: Unlimited.
            Reward: Limited to premium received.

    Short Call Butterfly

        Category: 3 Leg Options Strategy
        Underlying: Nifty Bank
        Trading Type: Intraday
        Required Margin: 35K
        Time Window: 09:30 – 15:00
        Explanation:
            Selling a butterfly spread using calls to profit from high volatility.
            Used when: Expecting high volatility.
            Risk: Limited to difference between strikes minus premium received.
            Reward: Limited to net premium received.

    Short Call Condor

        Category: 4 Leg Options Strategy
        Underlying: Nifty Bank
        Trading Type: Intraday
        Required Margin: 40K
        Time Window: 09:30 – 15:00
        Explanation:
            Selling a call condor to earn premium in a neutral range.
            Used when: Expecting low volatility within range.
            Risk: Limited to spread width minus premium received.
            Reward: Limited to net premium received.

    Short Put

        Category: 1 Leg Options Strategy
        Underlying: Nifty Bank
        Trading Type: Intraday
        Required Margin: 25K
        Time Window: 09:30 – 15:00
        Explanation:
            Selling a put option to earn premium when expecting limited downward movement.
            Used when: Neutral to bullish outlook.
            Risk: Substantial if underlying falls.
            Reward: Limited to premium received.

    Short Straddle

        Category: 2 Leg Options Strategy
        Underlying: Nifty Bank
        Trading Type: Intraday
        Required Margin: 40K
        Time Window: 09:30 – 15:00
        Explanation:
            Selling ATM call and put to earn premium expecting low volatility.
            Used when: Expecting low volatility.
            Risk: Unlimited in either direction.
            Reward: Limited to net premium received.

    Short Strangle

        Category: 2 Leg Options Strategy
        Underlying: Nifty Bank
        Trading Type: Intraday
        Required Margin: 35K
        Time Window: 09:30 – 15:00
        Explanation:
            Selling OTM call and put options to earn premium in a wide range.
            Used when: Expecting low volatility.
            Risk: High if underlying moves significantly.
            Reward: Limited to net premium received.

    SILVER Scalping

        Category: Commodity Intraday Strategy
        Underlying: SILVER
        Trading Type: Intraday
        Required Margin: 15K
        Time Window: 09:30 – 15:00
        Explanation:
            Scalping strategy on SILVER involves capturing small intraday movements.
            Used when: Quick profits from minor price changes.
            Risk: Limited to margin used.
            Reward: Small but frequent profits.

    Stocks - MACD

        Category: Technical Stock Strategy
        Underlying: Selected Stocks
        Trading Type: Intraday / Positional
        Required Margin: 20K
        Time Window: 09:30 – 15:00
        Explanation:
            Trades based on MACD crossover signals.
            Used when: Trend reversal or momentum detection.
            Risk: Limited by stop loss.
            Reward: Profit depends on trend strength.

    Stocks - Moving Average Crossover

        Category: Technical Stock Strategy
        Underlying: Selected Stocks
        Trading Type: Intraday / Positional
        Required Margin: 20K
        Time Window: 09:30 – 15:00
        Explanation:
            Trades triggered when short-term MA crosses long-term MA.
            Used when: Trend confirmation.
            Risk: Limited by stop loss.
            Reward: Depends on sustained trend.

    Stocks - RSI

        Category: Technical Stock Strategy
        Underlying: Selected Stocks
        Trading Type: Intraday / Positional
        Required Margin: 20K
        Time Window: 09:30 – 15:00
        Explanation:
            Trades based on RSI overbought/oversold signals.
            Used when: Momentum reversal expected.
            Risk: Limited by stop loss.
            Reward: Depends on price correction.

    Stocks - Stochastic

        Category: Technical Stock Strategy
        Underlying: Selected Stocks
        Trading Type: Intraday / Positional
        Required Margin: 20K
        Time Window: 09:30 – 15:00
        Explanation:
            Trades based on stochastic indicator signals.
            Used when: Market overbought/oversold conditions.
            Risk: Limited by stop loss.
            Reward: Depends on price correction.

    Stocks - Supertrend

        Category: Technical Stock Strategy
        Underlying: Selected Stocks
        Trading Type: Intraday / Positional
        Required Margin: 20K
        Time Window: 09:30 – 15:00
        Explanation:
            Trades follow the Supertrend indicator.
            Used when: Detecting trend continuation or reversal.
            Risk: Limited by stop loss.
            Reward: Depends on trend movement.

    Synthetic Call

        Category: 2 Leg Options Strategy
        Underlying: Nifty Bank
        Trading Type: Intraday
        Required Margin: 35K
        Time Window: 09:30 – 15:00
        Explanation:
            Synthetic call mimics a long call by buying underlying and buying a put.
            Used when: Bullish outlook with risk control.
            Risk: Limited to premium and cost of underlying.
            Reward: Unlimited potential.

    Synthetic Put / Protective Call

        Category: 2 Leg Options Strategy
        Underlying: Nifty Bank
        Trading Type: Intraday
        Required Margin: 35K
        Time Window: 09:30 – 15:00
        Explanation:
            Protective call involves holding short underlying and buying call to limit risk.
            Used when: Bearish outlook with risk control.
            Risk: Limited by call premium.
            Reward: Substantial if underlying declines.

    USDINR - BUY - Intraday

        Category: Forex Intraday Strategy
        Underlying: USDINR
        Trading Type: Intraday
        Required Margin: 15K
        Time Window: 09:30 – 15:00
        Explanation:
            Buy position on USDINR for intraday profit.
            Used when: Expecting USDINR rise.
            Risk: Limited by stop loss.
            Reward: Profit depends on currency movement.


**Compare Strategies and Baskets**: This tool allows users to perform a side-by-side analysis of the performance of different algorithms or groups of strategies. This feature helps in evaluating and optimizing a trading portfolio by highlighting key performance metrics for each item.

**Calculator**: The Calculator is a utility designed to assist traders with various financial and trading-related computations. It can be used to quickly calculate potential profit and loss, required margin, or other essential metrics before placing a trade. It includes a scalping and a margin calculator.

**Alerts**: Allow users to set up automated notifications for specific market events or conditions. Users can configure alerts for price changes, indicator triggers, or news releases to stay informed without constant monitoring.

**Market News**: The Market News section provides real-time updates and headlines relevant to the financial markets. This feature is intended to help users stay informed about events that may impact their trading decisions.

**Market Holidays**: The Market Holidays calendar displays a list of upcoming dates when financial markets will be closed. This is a crucial reference to plan trading activities and avoid placing orders on non-trading days.

**Stock Screener**: A tool that allows users to filter and sort through a wide range of stocks based on specific criteria, such as price, market capitalization, technical indicators, or fundamental data. This helps users quickly identify potential trading opportunities.

## 4. Features

### Algo Trading

The core of MarketMaya is its strategy-building feature, which allows you to create and automate trading algorithms without coding.

#### Strategy Builder

**Description**: This module provides a user-friendly interface to define your trading rules. You can use pre-built templates or customize your own strategy by setting conditions for entry and exit based on various technical indicators (e.g., Moving Averages, RSI).

**Usage**:
1. Navigate to the Strategies tab.
2. Click Create New Strategy.
3. Name your strategy and select the instrument and segment.
4. Use the dropdown menus to define your entry and exit rules (e.g., If 'RSI' crosses above '70', then 'Buy').
5. Set execution rules (LONG ONLY, SHORT ONLY, etc.) and other parameters like capital and stop-loss.

#### Backtesting

**Description**: Before deploying a strategy live, you can test its historical performance. MarketMaya's backtesting engine uses historical data to generate a detailed report, showing how your strategy would have performed over a specific period.

**Usage**:
1. After creating a strategy, click the Backtest button.
2. Select a historical time frame (e.g., 3 months, 1 year, 3 years).
3. Run the backtest. The platform will generate a report showing P&L, drawdown, and other key metrics.

### Manual Trading

While the platform is focused on automation, it also supports manual trading functionalities.

#### Placing Orders

**Description**: From the dashboard or the instrument's detailed view, you can manually place market, limit, or stop orders.

**Usage**:
1. Select the instrument you wish to trade.
2. Click the Buy or Sell button.
3. Enter the order quantity, type, and price (for limit/stop orders).
4. Confirm the order details and click Place Order.

#### Charts

**Description**: Integrated charting tools provide real-time price feeds and technical analysis capabilities. You can add indicators, draw trendlines, and analyze market trends.

### Risk Management

MarketMaya includes several tools to help you manage your exposure and protect your capital.

#### Stop-Loss

**Description**: A feature that automatically exits a position when the price reaches a predetermined loss level, limiting potential downside.

#### Daily Loss Limit

**Description**: Set a maximum P&L loss for the day. If this threshold is breached, the system can be configured to halt all trading activity for the remainder of the session.

#### Portfolio View

**Description**: A holistic view of your entire portfolio, showing the cumulative performance of all open positions and strategies, helping you monitor overall risk.

## 5. Analytics & Reports

### Performance Reports

- **P&L Report**: Provides a detailed breakdown of your profits and losses over a chosen period.
- **Trade History**: A log of all executed trades, including timestamps, instrument, price, and P&L.
- **Backtest Reports**: Detailed analysis of simulated strategy performance, including net P&L, drawdown, and win-rate.

## 6. Strategy / Basket Analysis

**Purpose**: The Strategy/Basket Analysis section provides detailed performance metrics of a trading strategy or basket. It helps users evaluate past results and risk profiles before deciding to deploy or adjust a strategy.

### Summary

The Summary panel displays the essential information about the selected strategy or basket:

- **Symbol**: The trading instrument associated with the strategy.
- **Margin and Capital**: Shows the required margin and the overall capital utilization.
- **Risk Profile**: Indicates the risk level of the strategy (for example, Very Aggressive).
- **Recovery Ratio**: Displays how effectively the strategy has recovered from drawdowns (for example, Moderate).
- **Type**: Specifies whether the strategy is Intraday or another category.

This overview gives traders a quick sense of the nature and suitability of the strategy.

### Day Analysis

The Day Analysis panel breaks down performance on a daily basis.

- **Trading Days**: Total number of days the strategy has been active.
- **Positive/Negative Days (%)**: Percentage of days closed in profit versus loss.
- **Consecutive Positive/Negative Days**: The longest streaks of profitable or losing days.
- **Day Average Trades**: The average number of trades executed per day.

This section helps assess how consistent the strategy is on a day-to-day basis.

### Month Analysis

The Month Analysis panel evaluates performance at a monthly level.

- **Total Months**: Number of months the strategy has been tracked.
- **Positive/Negative Months (%)**: Proportion of profitable vs unprofitable months.
- **Monthly Average Trades**: Average number of trades carried out each month.

This provides a wider view of consistency and seasonal performance patterns.

### Year Analysis

The Year Analysis panel shows the long-term effectiveness of the strategy.

- **Total Years**: Number of years of strategy performance available.
- **Positive/Negative Years (%)**: Ratio of profitable years compared to unprofitable ones.
- **Yearly Average Trades**: Average trades per year.

This gives users confidence about the reliability of strategies across different market cycles.

### Trade Analysis

The Trade Analysis panel gives a detailed breakdown of every trade outcome.

- **Total Trades**: The overall number of trades executed.
- **Positive/Negative Trades (%)**: Distribution of profitable vs losing trades.
- **Cover, Target, Stop Loss**: Outcomes of trades that closed due to cover, profit target, or stop loss triggers.
- **Consecutive Target/SL Trades**: Longest sequences of trades that ended in targets or stop losses.
- **Master Targets & SL Counts**: Total times the strategy achieved its highest profit or hit its maximum stop.
- **Buy vs Sell Trades**: Distribution of trades entered as buy positions versus sell positions.

This analysis helps users understand how the strategy reacts in different conditions and where most gains or losses occur.

### Drawdown

The Drawdown panel highlights periods of decline and recovery.

- **Down Start Date**: When the drawdown period began.
- **Max Down Date**: When the maximum drawdown was reached.
- **Recovery Date**: When the drawdown was fully recovered.
- **Recovery Period**: Duration it took for the strategy to recover from the maximum drawdown.

This information is critical for understanding potential risks and capital endurance during adverse periods.

## 7. How to Map a Trading Account

### For brokers like Zerodha

You may perform the following to get an API key of your account as follows:

**Sign up for Kite Connect** in order to get it: https://support.zerodha.com/category/trading-and-markets/general-kite/kite-api/articles/how-do-i-sign-up-for-kite-connect

You can sign up for Kite Connect and get your API key by creating a developer account, choosing your plan, and creating an app. The process takes just a few minutes and gives you access to Zerodha's trading APIs.

#### Sign up for Kite Connect

1. Visit developers.kite.trade/signup to access the signup page.
2. Complete the registration form with the following details:
   - **Kite Connect Email**: Enter your email address (preferably the one linked to your Zerodha account)
   - **Your Name**: Enter your full name
   - **Password & Repeat Password**: Create a strong password for your developer account
   - **Phone**: Provide your mobile number
   - **State of Residence**: Select your state from the dropdown menu
3. Tick the checkbox to agree to the Terms and Conditions, then click on Sign Up.

#### Choose your Kite Connect plan

You can select from two available plans:

- **Kite Connect Personal API (Free)**: You can place orders and track your positions, holdings, and funds. This plan does not include live market data and historical data.
- **Kite Connect (Paid) API**: You get all Personal API features plus access to live market data and historical data at no additional cost. This plan costs ₹500 per month per API key.

#### Create your app and get API credentials

After you subscribe to your chosen plan:

1. Navigate to the My Apps section.
2. Click on Create New App.
3. Fill in the required information:
   - **App Name**: Enter your application's name
   - **Zerodha Client ID**: Enter your Zerodha client ID
   - **Redirect URL**: Enter the URL required for OAuth authentication (you can use localhost during testing, such as http://127.0.0.1:8000)
   - **Postback URL**: Enter the URL for order update notifications (optional - postbacks trigger when you modify open orders or receive partial fills)
   - **Description**: Provide a brief description of your app

Once you create your app, you will receive:
- **API Key**: Your unique identifier for API access
- **API Secret**: Your private authentication key (keep this secure)

These items are to be pasted into the fields of the mapping window in MarketMaya.

### For other brokers like 5paisa

You need to have an active account and then you may fetch your client code which usually is your permanent id. Thus, log in to 5paisa's Developer API portal or use their official login flow. After logging in with your 5paisa credentials, the portal (or API call) will generate an Access Token for you. These two items are then to be pasted into the mapping window in MarketMaya.

## 8. Main [Home] Screen Top Right Items

### Help desk

It allows you to contact us for help. You may call our Sales & Demo team and the operations & support too. You may also raise tickets and view their statuses.

### Notifications

Where you may view the notifications meant for you.

### Profile

You can perform different actions like:

- Directly access your Account [Settings -> Account].
- Directly go to account mapping
- Set up Two Factor Authentication [2FA] It requires the Google Authenticator for setup. You may scan the QR Code or copy the string generated just from there. Upon getting it into the Authenticator app, you'll be provided with a TOTP which you will have to paste back in the 2FA Window in MarketMaya for successful setup.
- You can toggle between Light and Dark themes too.

### Logout

To logout of your current session / account.

## 9. Value Added Services

The Value Added Services menu can be accessed by clicking the Multiicon logo located at the top-right corner of the website. This section provides additional tools and services that extend beyond core trading features.

### Candlestick Scanner

The Candlestick Scanner is an application that scans and identifies key candlestick patterns in real time. By highlighting major market patterns across multiple time frames, it helps traders anticipate price movements and make informed decisions. The scanner is available as a separate mobile app, which can be downloaded from the App Store and Google Play Store.

### Bonton Holidays

Bonton Holidays is an integrated travel service available within the platform. It offers a wide range of booking and travel-related solutions, making it easy to manage both personal and business travel needs. Users can access:

- **Flight Booking**: Book flights to destinations worldwide.
- **Hotel Booking**: Search and reserve hotels based on requirements and budget.
- **Bus Booking**: Secure tickets for intercity and regional bus travel.
- **Holiday Booking**: Plan and book holiday packages tailored to personal preferences.
- **Visa Service**: Get expert help with visa applications and documentation.

This section is designed to provide convenience by integrating commonly used travel services directly within the trading platform's ecosystem.

## 10. Rules & Policies

### Trading Restrictions

The platform may have specific limitations on order size or frequency based on your account type or brokerage integration.

### Order Limits & Margins

All trades are subject to the margin and order limits set by the integrated broker. MarketMaya displays these metrics to help you manage your positions.

### Legal Disclaimers

MarketMaya provides trading tools for informational and analytical purposes. It is not an investment advisor. Users are advised to conduct their own due diligence and are solely responsible for their trading decisions.



## 11. Troubleshooting & FAQs

### Common Login Issues

- Ensure your CAPS LOCK key is off.
- Verify you are using the correct email and password.
- Use the "Forgot Password" link if necessary.

### Order Rejections/Errors

- Check if you have sufficient margin/capital for the order.
- Verify that the trading symbol and order details are correct.
- Ensure the market is open for trading the selected instrument.

### Connectivity Issues

- Check your internet connection.
- Refresh the page. If the issue persists, contact MarketMaya support.

## 12. Appendix

### Glossary of Terms

- **Algo (Algorithmic Trading)**: The use of a computer program to place trades based on predefined instructions
- **Backtesting**: Testing a trading strategy on historical data to see how it would have performed.
- **Multi-leg**: A trading strategy that involves multiple options or stock positions at the same time.
- **Scalping**: A trading strategy that attempts to make many small profits from minor price changes.
- **Margin**: The amount of money a trader needs to have in their account to open a leveraged position.

For specific keyboard shortcuts or API references, please refer to the platform's official support documentation.

## 13. Supported Brokers

### Indian Market (87 brokers)

5 Paisa, AB, AC Agarwal, Achintya, ACML, Affluence, AGS, Alice Blue, ANS Pvt Ltd, Arham Shares, Arham Wealth, Arihant, Asiatic Stock, Bhansali, Bigul, BVCPL, Choice, Definedge Securities, Dhan, Econo, Espresso, Excel Stock Broking Pvt Ltd, FINDOC, Finvasia, FlatTrade, Fyers, GILL Broking, Goldmine, HKKR (Infinn) - Client, IIFL, India Advantage, Indiabulls Securities Limited, Indira Securities, Indo Thai Securities Ltd, Inventure, InvestMentor, iwealth By Wealthstreet, Jainam - Spark, JF - XTS, KC Securities, Kotak Securities, Kunvarji - SaralTradeX, Labdhi, Lakshmi Shree, LKP, MarketHub - SaralTradex, Marwadi Online, MasterTrust, Matalia, Monarch, Motilal Oswal, Nirmal Bang - XTS, Nuvama, Other Broker, Parasram - Tradex, Paytm Money, Phillip Capital, Profit Mart, RELEVANCE BROKING, Religare, Rmoney, Rudra Shares, SAS Online, Shah Investors, Share India, Sharekhan, Simulation Broker, SKSE Securities Limited, Sky Broking, SMC, SMC Online, SpreadX, StoxBox, Stoxkart, Sunflower Broking, Sunidhi, Sushil Finance, SW Capital, Swastika, Thinc Redblu, Trade Smart, Trustline, Upstox, Wealth First, Wealthstreet, ZEBU - XTS, Zerodha.

### Crypto Market (1 broker)

Binance

### India Market (1 broker)

mStock