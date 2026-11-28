# Harper's Bar Pour Cost and Inventory Tracker

## Business Problem
Harper's Bar tracks liquor inventory and drink sales separately, so it is hard
to tell when bottles are being over-poured or when inventory goes missing. This
app keeps the bottle inventory and daily sales in one place so the manager can
compare how much liquor was used against how much was sold.

## Business Question
Which bottles are losing money to over-pouring, and does using a jigger
instead of a free pour lower our pour cost?

## How to Run
1. Open the project folder in VS Code
2. Run `mainpage.py`
3. Choose an option from the menu

## Menu Options
1. View Inventory
2. Add or Restock a Bottle
3. Record a day's sale
4. Inventory Comparison - ounces used vs ounces sold for each bottle
5. Flag when inventory vs sales are different - lists days off by more than 10%
6. Pour cost report with charts - prints totals, best seller, and pour cost by bottle and pour type, then shows and saves 2 charts comparing free pour and jigger
7. Run 30-day simulation
8. Save and exit

## Files
- `mainpage.py` - shows the menu and runs the menu loop. This is the file you run.
- `bar.py` - data module: loads and saves the CSV files, views inventory, restocks bottles, and records sales
- `reports_graphs.py` - compares inventory to sales, flags differences, and makes the pour cost report and charts
- `simulation.py` 
- `inventory.csv` - bottle cost, drink price, and ounces on hand for each bottle
- `sales.csv` - daily drink sales that have been recorded
- `inventory_counts.csv` - starting and ending ounces counted each day
- `pour_cost_by_bottle.png` - bar chart of pour cost for each bottle, free pour vs jigger
- `oz_per_drink_by_day.png` - line chart of the average ounces poured per drink each day
- `simulation_results.png` 


## Charts

![Pour cost by bottle, free pour vs jigger](pour_cost_by_bottle.png)

Every bottle has a lower pour cost with a jigger, so the bar should keep using jiggers for all drinks.

![Average ounces poured per drink by day](oz_per_drink_by_day.png)

Bartenders poured about 2 oz per drink with a free pour, but once jiggers started on Oct 16 every drink stayed close to the 1.5 oz target.


## Simulation

Question: How much money is over-pouring costing us each month, and should bartenders be required to use a jigger?

How it works: Each night, a random number of drinks (40 to 130, based on our sales.csv) are sold. Each drink comes from a random bottle in our inventory. A free pour puts a random 1.5 to 2.5 oz in the glass, and a jigger pours a random 1.45 to 1.55 oz. Anything over 1.5 oz is waste, and I used each bottle's cost per ounce to turn it into dollars. I simulated 500 months (30 nights each) for 0%, 25%, 50%, 75%, and 100% of drinks poured with a jigger, and found the average waste per month.

Simulation results

Jigger %	Avg waste per month
0%	about $1,395
25%	about $1,043
50%	about $696
75%	about $347
100%	about $0

Recommendation: Require a jigger on every drink. Free pouring costs about $1,400 a month in wasted liquor, and only 100% jigger use keeps waste under our goal of $100 a month. Every 25% more jigger use saves about $350 a month. If the manager wants to let bartenders free pour during a rush to keep drinks moving, requiring a jigger on 75% of drinks still saves over $1,000 a month.

Assumption: Every free pour is equally likely to be anywhere from 1.5 to 2.5 oz. In real life, some bartenders are more accurate than others, and pours probably get bigger on busy nights when bartenders are rushing.

## Author
Karin Ferguson

