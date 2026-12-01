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
1. Clone the repository: git clone https://github.com/KFerguson06/Harper-s-Bar-Alcohol-Waste-Check cd Harper-s-Bar-Alcohol-Waste-Check
2. Install the library this app uses:pip install matplotlib
3. Run the app (use python3 on a Mac): python mainpage.py
4. Choose an option from the menu. When a chart window opens, close it to go back to the    menu. 
5. Choose 8 to save and exit, or 9 to exit without saving.

## Menu Options
1. View Inventory: shows each bottle's cost, drink price, and ounces on hand.
2. Add or Restock a Bottle: adds bottles to one already in the inventory, or adds a new bottle with its cost and drink price.
3. Record a day's sale: records the drinks sold for one bottle on one day, the pour type (free pour or jigger), and the ounces left at closing.
4. Inventory Comparison: shows the ounces each bottle should have used compared with the ounces it did use.
5. Flag days when inventory and sales don't match: lists every day a bottle was off by more than 10% and totals the cost of over-poured liquor.
6. Pour cost report with charts: prints sales totals, the best seller, and pour cost by bottle and by pour type, then shows and saves two charts.
7. Run jigger simulation: simulates 500 months for each jigger choice, prints a table and a recommendation, and saves a chart.
8. Save and exit: saves the inventory, sales, and counts to the CSV files and closes the app.
9. Exit without saving: asks you to type yes, then closes the app without changing the CSV files. Use this after practice or test entries.

## Files
- `mainpage.py` - shows the menu and runs the menu loop. This is the file you run.
- `bar.py` - data module: loads and saves the CSV files, views inventory, restocks bottles, and records sales
- `reports_graphs.py` - compares inventory to sales, flags differences, and makes the pour cost report and charts
- `simulation.py` - simulates months of over-pouring with different amounts of jigger use and recommends one.
- `inventory.csv` - bottle cost, drink price, and ounces on hand for each bottle
- `sales.csv` - drinks sold and revenue for each bottle each day, with the pour type used.
- `inventory_counts.csv` - ounces in each bottle at the start and end of each day.
- `pour_cost_by_bottle.png` - bar chart of pour cost for each bottle, free pour vs jigger
- `oz_per_drink_by_day.png` - line chart of the average ounces poured per drink each day
- `simulation_results.png` - bar chart of the average liquor wasted per month for each amount of jigger use.
- `.gitignore` - tells Git which files to leave out of the repository.


## Charts

![Pour cost by bottle, free pour vs jigger](pour_cost_by_bottle.png)

This chart shows the owner that every bottle has a lower pour cost with a jigger than with a free pour. The pricey bottles lose the most: Mijenta Tequila dropped from about 33% to about 25%.

![Average ounces poured per drink by day](oz_per_drink_by_day.png)

This chart shows the owner that bartenders poured about 2 oz per drink when free pouring (Oct 1–15). Once jiggers started on Oct 16, every day stayed close to the 1.5 oz target.


## Simulation

Question: How much money is over-pouring costing us each month, and should bartenders be required to use a jigger?

How it works: Each night, a random number of drinks (40 to 130, based on our sales.csv) are sold. Each drink comes from a random bottle in our inventory. A free pour puts a random 1.5 to 2.5 oz in the glass, and a jigger pours a random 1.45 to 1.55 oz. Anything over 1.5 oz is waste, and I used each bottle's cost per ounce to turn it into dollars. I simulated 500 months (30 nights each) for 0%, 25%, 50%, 75%, and 100% of drinks poured with a jigger, and found the average waste per month.

## Simulation results

Jigger use	Avg waste per month
0%	        about $1,395
25%	        about $1,045
50%	        about $710
75% 	    about $375
100%	    about $35

Recommendation: Require a jigger on every drink. Free pouring wastes about $1,400 a month, and only 100% jigger use keeps waste under the manager's goal of $300 a month. Each extra 25% of jigger use saves about $350 a month.

Trade-off: Jiggers are a little slower. If the manager wants bartenders to free pour during a rush to keep drinks moving, requiring a jigger on 75% of drinks still saves over $1,000 a month, but it misses the $300 goal.

Assumption: Every free pour is equally likely to be anywhere from 1.5 to 2.5 oz. In real life, some bartenders are more accurate than others, and pours probably get bigger on busy nights when bartenders are rushing.

## Author
Karin Ferguson

