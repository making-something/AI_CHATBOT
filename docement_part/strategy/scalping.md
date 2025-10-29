# Professional Guide to Scalping Strategy Configuration

## Introduction

- What is scalping?
- How it work?
- What strategy can be build using scalping?

## Main Configuration

### Strategy Name

- *Explanation*: A user-defined identifier for the scalping strategy, allowing easy reference and management. It should be descriptive to reflect the strategy's focus.
- *Example*: "BankNifty Buy Scalping"
- *Properties*: String input; no specific constraints beyond uniqueness for the user's portfolio.

### Symbol

This section defines the financial instrument to trade, including exchange, segment, and specifics for derivatives.

#### Exchange

- *Explanation*: The marketplace where the asset is traded. Indian exchanges dominate, with Binance for cryptocurrencies.
- *Properties*: Selection from predefined options:
  - *BFO*: Likely refers to BSE Futures & Options or a specialized segment; used for derivatives on the Bombay Stock Exchange (BSE).
  - *Binance*: A global cryptocurrency exchange, supporting spot and derivatives trading in crypto assets. (Note: Not a traditional Indian exchange but integrated for crypto scalping.)
  - *BSE*: Bombay Stock Exchange, India's oldest stock exchange, handling equities and derivatives.
  - *CDS*: A credit default swap (CDS) is a contract where one party (the buyer) pays a premium to another party (the seller) to be protected against a specific debt instrument defaulting.
  - *MCX*: Multi Commodity Exchange, focused on commodities like gold, oil, and metals.
  - *NFO*: NSE Futures & Options, a segment of the National Stock Exchange for derivatives.
  - *NSE*: National Stock Exchange, India's largest exchange for equities, derivatives, and indices like Nifty.
- *Usage*: Determines available symbols and regulatory margins.

#### Segment

Hedging: Protect loss

- *Explanation*: Specifies the type of market segment.
- *Properties*:
  - *FUT*: Futures contracts, agreements to buy/sell an asset at a future date at a predetermined price.
  - *OPT*: Options contracts, giving the right (but not obligation) to buy/sell at a strike price.
- *Usage*: FUT for directional bets with leverage; OPT for strategies involving premiums and volatility.

#### Symbol

- *Explanation*: The ticker or name of the underlying asset.
- *Example*: "BANKNIFTY" for Bank Nifty index or "USDINR" for USD-INR currency pair.
- *Properties*: String input; must match exchange listings.
- *Usage*: Core identifier for the traded instrument.

#### Contract

- *Explanation*: Refers to the contract month in futures/options, indicating proximity to expiry.
- *Properties*:
  - *NEAR*: Nearest expiry (current month), higher liquidity but closer to settlement.
  - *NEXT*: Next month's contract, for slightly longer holds.
  - *FAR*: Farther expiry (e.g., 2-3 months out), lower liquidity but useful for trends.
- *Usage*: Affects premium decay in options and rollover needs.

#### Expiry

- *Explanation*: The cycle on which the contract expires.
- *Properties*:
  - *Monthly*: Standard for most futures; expires on the last Thursday of the month.
  - *Weekly for NFO PUT*: Specific to NSE options (e.g., BankNifty puts), expiring weekly for higher frequency trading.
- *Usage*: Weekly expiries increase scalping opportunities due to frequent settlements.

#### ATM (At the Money)

- *Explanation*: Indicates if the option's strike price equals the current market price of the underlying.
- *Properties*: Boolean or selection; ATM options have zero intrinsic value but high time value.
- *Usage*: Preferred for scalping due to liquidity and sensitivity to price changes.

#### Strike Price

- *Explanation*: The fixed price at which the option holder can buy (call) or sell (put) the underlying.
- *Properties*: Numeric; must align with exchange intervals (e.g., 100-point steps for indices).
- *Usage*: Determines moneyness (ITM, ATM, OTM) and potential profitability.

#### Option Type

- *Explanation*: Type of option contract.
- *Properties*:
  - *CE*: Call Option (right to buy).
  - *PE*: Put Option (right to sell).
- *Usage*: CE for bullish scalps; PE for bearish.

### Lot/Quantity

- *Explanation*: The quantity or lot size per trade; exchanges define standard lots (e.g., 25 for BankNifty).
- *Properties*: Integer; system places this amount at each averaging step.
- *Usage*: Controls position size; higher quantities amplify profits/losses.

### Trading Type

- *Explanation*: Defines the holding period.
- *Properties*:
  - *Intraday*: Positions squared off same day; leverages margin benefits.
  - *Positional*: Held overnight; subject to higher margins.
- *Usage*: Intraday suits pure scalping to avoid overnight risks.

### Product

- *Explanation*: Order type affecting margins and settlement in Indian brokers.
- *Properties*:
  - *MIS*: Margin Intraday Square-off; high leverage for day trades, auto-close if not exited.
  - *NRML*: Normal; for positional derivatives with standard margins.
  - *CNC*: Cash and Carry; delivery-based equity, no leverage.
  - *MTF*: Margin Trading Facility; borrow funds for holdings beyond T+1.
- *Usage*: MIS ideal for scalping due to leverage.

### Jobbing Start Time

- *Explanation*: Time to begin scalping activities.
- *Example*: 09:15 IST.
- *Properties*: Time format; aligns with market open.
- *Usage*: Automates entry during volatile periods.

### Jobbing End Time

- *Explanation*: Time to stop new positions.
- *Example*: 15:00 IST.
- *Properties*: Time format; prevents late-day risks.
- *Usage*: Ensures square-off before close.

### Jobbing Side

- *Explanation*: Direction of initial and averaging trades.
- *Properties*:
  - *BUY*: Long positions; average down on dips.
  - *SELL*: Short positions; average up on rises.
- *Usage*: Defines bias (bullish/bearish).

### Average

- *Explanation*: Interval for adding positions to reduce average cost (averaging down/up).
- *Example*: 100 points or percentage; triggers new orders.
- *Usage*: Risk management in volatile scalps.

### Target

- *Explanation*: Profit level to exit positions.
- *Example*: 100 points or percentage.
- *Usage*: Locks in small gains per trade.

## Advanced Configuration

### Jobbing Start Price

- *Explanation*: Specific price to initiate jobbing; 0 for immediate start.
- *Example*: 40500 for BankNifty.
- *Properties*: Numeric; acts as entry trigger.
- *Usage*: Waits for favorable levels.

### Jobbing End Price

- *Explanation*: Price to halt averaging, limiting downside.
- *Example*: 38500 for BankNifty.
- *Properties*: Numeric.
- *Usage*: Protects against excessive losses.

### Maximum Average Steps

- *Explanation*: Maximum number of averaging trades.
- *Example*: 3 steps at 100 points each.
- *Properties*: Integer.
- *Usage*: Caps risk exposure.

### Maximum Target Steps

- *Explanation*: Maximum steps on profit side; 0 for unlimited.
- *Example*: 2 steps for profit targets.
- *Properties*: Integer.
- *Usage*: Manages trailing profits.

### Reset Cycle after Steps on Positive MTM

- *Explanation*: Resets strategy if Mark-to-Market (MTM) is positive after set steps. MTM recalculates position value daily.
- *Example*: Reset after 5 steps with positive MTM.
- *Properties*: Integer; 0 disables.
- *Usage*: Books profits and restarts cycle.

### Required Margin

- *Explanation*: Minimum capital needed, based on leverage and position size.
- *Properties*: Numeric.
- *Usage*: Ensures compliance with broker rules.

### Exit Order Product Type

- *Explanation*: Product code for closing orders.
- *Properties*: Same as main Product options (MIS, NRML, CNC, MTF).
- *Usage*: Optimizes exit margins.

### Opening Qty/Lot

- *Explanation*: Initial trade size before averaging.
- *Properties*: Integer.
- *Usage*: Sets base position.

### Flags

Boolean toggles for advanced behaviors.

#### Increase/Multiply Qty on Average

- *Explanation*: Escalates quantity in subsequent averages (e.g., martingale style).
- *Properties*: True/False.
- *Usage*: Amplifies recovery but increases risk.

#### Sqroff on Max Avg. Steps

- *Explanation*: Auto-square off (close all) at max steps.
- *Properties*: True/False.
- *Usage*: Stop-loss mechanism.

#### Calculate Qty on Market Jump

- *Explanation*: Adjusts quantity for gaps (e.g., 2x for 200-point jump).
- *Properties*: True/False.
- *Usage*: Handles volatility spikes.

#### Sqroff by Master TP SL

- *Explanation*: Squares off on overall Take Profit (TP) or Stop Loss (SL).
- *Properties*: True/False.
- *Usage*: Portfolio-level protection.

#### Auto Rollover

- *Explanation*: Automatically shifts to next contract on expiry.
- *Properties*: True/False.
- *Usage*: Maintains continuity in positional trades.

## Description

- *Explanation*: User-provided overview of the strategy's logic and goals.
- *Example*: "Scalping BankNifty calls with 100-point averaging and 2-step targets."
- *Properties*: Text field.
- *Usage*: Documentation for review or sharing.

## HELP

### Strategy Name

Define your strategy name. Ex. USDINR buy scalping

### Symbol

Select symbol for scalping jobbing ex. USDINR FUT NEAR MONTHLY

### Quantity

Enter jobbing quantity. the system will place an order with a given quantity at every average steps

### Trading Type

There are 2 options Intraday & Positional. If you select the Intraday option then the system will close your position at the given exit time.

### Jobbing Start Time

Select jobbing start time. As per the given time system will start jobbing.

### Jobbing End Time

Select jobbing end time. As per the given time system will not take any position after this time.

### Jobbing Side

There are 2 types of jobbing side, 1. BUY & 2. SELL. If you have selected BUY then the system will start jobbing on BUY Side.

### Average

Define average by point of percentage(%).
Ex. Selected symbol is Banknifty and average by 100 points.
i.e. Jobbing started at 40500 now system will take a new position at 40400,40300 and so on

### Target

Define target by point of percentage(%).

Ex. Selected symbol is Banknifty and target by 100 points.
i.e. Jobbing started at 40500 now system will close a position at 40600

### Jobbing Start Price

Define jobbing start price if you want to take a position when the market price rich at your given start price
Ex. Jobbing Start Price = 40500
Ex. Selected symbol is BANKNIFTY and the current market price is 40400 now system will not take a position until the market price becomes 40500
If you have entered jobbing start price = 0 then your jobbing will start immediately when you start the strategy

### Jobbing End Price

Define jobbing end price to protect maximum average steps.

Ex. Jobbing End Price = 38500

Ex. Selected symbol is BANKNIFTY and jobbing was started at 40500 now the system will take average steps until 38500 after that system will not take any new position in downside

### Maximum Average Steps

As per the defined steps system will take a position on the downside.

Ex. the Selected symbol is BANKNIFTY and jobbing started @ 42500 and maximum average steps = 3 and average by 100 points
as per the above configuration system will take position till 42300 only below this price system will not take any new position

### Maximum Target Steps

Define maximum target steps for the profit side.
Ex. Maximum Target Steps = 2
Ex. Jobing is started at 42500 and target points = 100 now if the market moves positive side then it will close the trade at 42600 and the new position will take at 42700.
The system will not take any new position above 42700
Note: 0 means no limit for the target side.
Maximum Target Steps = 0 means there is no restriction

### Reset cycle On Positive MTM

Define steps for Reset Cycle on Positive MTM

Ex. Reset Cycle on Positive MTM = 5

The system will reset your cycle if the current average steps are 5 or above and the current MTM is positive then it will sqroff all open positions and start with a new cycle
Reset Cycle on Positive MTM = 0 means no auto reset cycle

### Sqroff on Maximum Average Steps

Book stop loss by maximum average steps.

Ex. Sqroff on Maximum Average Steps = True and Maximum average steps = 3 then the system will sqroff all positions at 4th average steps.

### Calculate Qty on Market Jump

The system will calculate the average qty if the market opens a gap up or down.

Ex. Jobbing started at 42500 and the average point is 100 if the market goes gap down by 200 points then the system will take the position of 2 qty

### Sqroff by Master Target SL

Define Master Target and Stoploss to stop the current jobbing cycle

### Auto Rollover

The system will close a position in the current contract and will take the position in the next contract automatically as per the defined time period.

## FAQ

### What is jobbing side in Scalping?

There are 2 types of jobbing side BUY & SELL

If you have selected BUY jobbing then the system will take the BUY side position and it will average the BUY side as per defined average points.

If you have selected SELL jobbing then the system will take the SELL side position and it will average the SELL side as per defined average points.

### What system will do on contract expiry symbols?

You can set the auto rollover option to carry forward the existing position.

### Can i scalping jobbing on BUY & SELL both side?

No, you cant start jobbing on both sides.
You can create multiple BUY & SELL side jobbing strategies.

### How to stop jobbing?

There are 4 ways to stop averaging.

1. Intraday sqroff
2. Master Target SL
3. Jobbing end price
4. Maximum average steps

### What system will do if next day market open with gap down in BUY side jobbing?

#### Option 1. Calculate qty on market jump = False

The system will take a new average position with defined qty if the market opens below your next average price.
Ex. If the market opens a gap down with 3X of your next average price then it will take a 1X qty position

#### Option 2. Calculate qty on market jump = True

The system will calculate qty based on the market jump and will take a position.
Ex. If the market opens a gap down with 3X of your next average price then it will take a 3X qty position \[if Calculate qty on the market jump is selected\]

### Can i use this plugin for intraday scalping?

Yes, you can set trading type as intraday and the system will close all open positions based on defined exit time.

### Which market segments are supported in this plugin?

All market segments are support like NSE-EQ,NFO,MCX,CDS,CRYPTO etc