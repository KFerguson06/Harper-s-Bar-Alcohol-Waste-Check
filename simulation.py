import random
import bar

MIN_DRINKS = 40          # fewest drinks sold in one night (our sales.csv low was 41)
MAX_DRINKS = 130         # most drinks sold in one night (our sales.csv high was 129)
FREE_POUR_MIN = 1.5      # smallest free pour, in ounces
FREE_POUR_MAX = 2.5      # biggest free pour, in ounces
JIGGER_MIN = 1.45        # smallest jigger pour, in ounces
JIGGER_MAX = 1.55        # biggest jigger pour, in ounces
NIGHTS_PER_MONTH = 30    # nights in one simulated month
TRIALS = 500             # number of months to simulate for each choice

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


