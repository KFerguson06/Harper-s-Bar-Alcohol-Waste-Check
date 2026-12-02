# Harper's Bar simulation: answers the business question
# "How much is over-pouring costing us each month, and should bartenders use a jigger?"


import random
import bar
import matplotlib.pyplot as plt

MIN_DRINKS = 40          # fewest drinks sold in one night (our sales.csv low was 41)
MAX_DRINKS = 130         # most drinks sold in one night (our sales.csv high was 129)
FREE_POUR_MIN = 1.5      # smallest free pour, in ounces
FREE_POUR_MAX = 2.5      # biggest free pour, in ounces
JIGGER_MIN = 1.45        # smallest jigger pour, in ounces
JIGGER_MAX = 1.55        # biggest jigger pour, in ounces
NIGHTS_PER_MONTH = 30    # nights in one simulated month
TRIALS = 500             # number of months to simulate for each choice
JIGGER_OPTIONS = [0, 25, 50, 75, 100]   # percent of drinks poured with a jigger to test
GOAL_WASTE = 300         # most waste per month (in dollars) the manager will accept

# Pours one drink and returns how many ounces went into the glass
# jigger_percent is the chance (0 to 100) that the bartender uses a jigger
def pour_one_drink(jigger_percent):
    if random.randint(1, 100) <= jigger_percent:
        return random.uniform(JIGGER_MIN, JIGGER_MAX)
    else:
        return random.uniform(FREE_POUR_MIN, FREE_POUR_MAX)

# Simulates one night at the bar and returns the dollars of liquor wasted
# by pouring more than 1.5 oz in each drink
def simulate_night(jigger_percent):
    wasted = 0
    drinks = random.randint(MIN_DRINKS, MAX_DRINKS)
    for drink in range(drinks):
        item = random.choice(list(bar.inventory))
        cost_per_oz = bar.inventory[item]["bottle_cost"] / bar.BOTTLE_OZ
        oz_poured = pour_one_drink(jigger_percent)
        extra_oz = oz_poured - bar.POUR_OZ
        wasted = wasted + extra_oz * cost_per_oz
    return round(wasted, 2)

# Simulates one month (30 nights) and returns the total dollars wasted that month
def simulate_month(jigger_percent):
    total = 0
    for night in range(NIGHTS_PER_MONTH):
        total = total + simulate_night(jigger_percent)
    return total

# Simulates many months and returns the average dollars wasted per month
def average_monthly_waste(jigger_percent, trials):
    total = 0
    for trial in range(trials):
        total = total + simulate_month(jigger_percent)
    return round(total / trials, 2)


# Tests each jigger percent, prints a table, and recommends the best choice
def run_simulation():
    if len(bar.inventory) == 0:
        print("\nThere are no bottles in the inventory to simulate. Choose 2 to add one.")
        return

    results = []

    print("\n===== Harper's Bar: Over-Pour Simulation =====")
    print("Simulating", TRIALS, "months of", NIGHTS_PER_MONTH, "nights for each jigger percent.")
    print("This may take a few seconds...\n")
    print("Jigger use   Avg waste per month   Saved vs. all free pour")
    for jigger_percent in JIGGER_OPTIONS:
        average = average_monthly_waste(jigger_percent, TRIALS)
        results.append(average)
        saved = results[0] - average
        print("  ", str(jigger_percent) + "%", "      ", bar.money(average), "            ", bar.money(saved))


# Recommend the lowest jigger percent that keeps waste under the goal
    recommended = -1
    for i in range(len(JIGGER_OPTIONS)):
        if results[i] < GOAL_WASTE and recommended == -1:
            recommended = JIGGER_OPTIONS[i]

    print("\nFree pouring every drink wastes about $", results[0], "a month.")
    if recommended == -1:
        print("None of the options kept waste under $", GOAL_WASTE, "a month.")
    elif recommended == 0:
        print("Recommendation: no jigger rule is needed. Waste is already under $", GOAL_WASTE, "a month.")
    else:
        print("Recommendation: require a jigger on at least", recommended,
              "% of drinks to keep waste under $", GOAL_WASTE, "a month.")


    # Bar chart: average waste per month for each jigger percent, with the goal as a dashed line
    labels = []
    goal_line = []
    for jigger_percent in JIGGER_OPTIONS:
        labels.append(str(jigger_percent) + "%")
        goal_line.append(GOAL_WASTE)

    plt.figure(figsize=(10, 6))
    plt.bar(labels, results, label="Avg waste per month")
    plt.plot(labels, goal_line, linestyle="--", color="gray", label="Goal ($" + str(GOAL_WASTE) + ")")
    plt.title("Average Liquor Waste per Month by Jigger Use")
    plt.xlabel("Percent of drinks poured with a jigger")
    plt.ylabel("Avg waste per month ($)")
    plt.legend()
    plt.tight_layout()
    plt.savefig("simulation_results.png")
    print("\nChart saved as simulation_results.png")
    plt.show()