# Harper's Bar data: loads and saves the CSV files, and views, restocks, and records sales

POUR_OZ = 1.5   # ounces in one drink
BOTTLE_OZ = 25.36   # ounces in one 750 ml bottle
MAX_BOTTLE_COST = 500     # highest bottle cost the app will accept, in dollars
MAX_DRINK_PRICE = 100     # highest drink price the app will accept, in dollars
MAX_BOTTLES_ADDED = 50    # most bottles that can be added at one time
FREE_POUR_OZ = 2.0    # ounces a free pour usually puts in one drink
JIGGER_OZ = 1.5       # ounces a jigger puts in one drink

inventory = {}
sales = []
counts = []

# Reads inventory.csv into the inventory dictionary
def load_inventory():
    with open("inventory.csv", "r") as file:
        file.readline()
        for line in file:
            if line.strip() != "":
                parts = line.strip().split(",")
                item = parts[0]
                inventory[item] = {"bottle_cost": float(parts[1]),
                               "drink_price": float(parts[2]),
                               "oz_on_hand": float(parts[3])}


# Writes the inventory dictionary back to inventory.csv
def save_inventory():
    with open("inventory.csv", "w") as file:
        file.write("item,bottle_cost,drink_price,oz_on_hand\n")
        for item in inventory:
            details = inventory[item]
            file.write(item + "," + str(details["bottle_cost"]) + "," +
                       str(details["drink_price"]) + "," + str(details["oz_on_hand"]) + "\n")

# Reads sales.csv into the sales list, one dictionary per sale
def load_sales():
    with open("sales.csv", "r") as file:
        file.readline()
        for line in file:
            if line.strip() != "":
                parts = line.strip().split(",")
                sale = {"date": parts[0],
                    "item": parts[1],
                    "pour_type": parts[2],
                    "drinks_sold": int(parts[3]),
                    "total_price": float(parts[4])}
                sales.append(sale)

# Writes the sales list back to sales.csv
def save_sales():
    with open("sales.csv", "w") as file:
        file.write("date,item,pour_type,drinks_sold,total_price\n")
        for sale in sales:
            file.write(sale["date"] + "," + sale["item"] + "," + sale["pour_type"] + "," +
                       str(sale["drinks_sold"]) + "," + str(sale["total_price"]) + "\n")

# Reads inventory_counts.csv into the counts list, one dictionary per bottle per day
def load_counts():
    with open("inventory_counts.csv", "r") as file:
        file.readline()
        for line in file:
            if line.strip() != "":
                parts = line.strip().split(",")
                count = {"date": parts[0],
                     "item": parts[1],
                     "oz_start": float(parts[2]),
                     "oz_end": float(parts[3])}
                counts.append(count)

# Writes the counts list back to inventory_counts.csv
def save_counts():
    with open("inventory_counts.csv", "w") as file:
        file.write("date,item,oz_start,oz_end\n")
        for count in counts:
            file.write(count["date"] + "," + count["item"] + "," +
                       str(count["oz_start"]) + "," + str(count["oz_end"]) + "\n")

# Turns a dollar amount into text with a $ and two decimal places, like $8.50
def money(amount):
    amount_text = str(round(float(amount), 2))
    parts = amount_text.split(".")
    if len(parts[1]) == 1:
        amount_text = amount_text + "0"
    return "$" + amount_text

# Keeps asking until the user types a number (like 12 or 12.50), then returns it
def get_number(prompt, smallest, largest):
    valid = False
    while not valid:
        answer = input(prompt).strip()
        if answer.replace(".", "", 1).isdigit():
            number = float(answer)
            if number >= smallest and number <= largest:
                valid = True
        if not valid:
            print("Please enter a number from", smallest, "to", str(largest) + ", like 12 or 12.50.")
    return number


# Keeps asking until the user types a whole number (like 5), then returns it
def get_whole_number(prompt, smallest, largest):
    valid = False
    while not valid:
        answer = input(prompt).strip()
        if answer.isdigit():
            number = int(answer)
            if number >= smallest and number <= largest:
                valid = True
        if not valid:
            print("Please enter a whole number from", smallest, "to", str(largest) + ".")
    return number

# Returns True if the date is typed as YYYY-MM-DD with a real month and day
def is_valid_date(date):
    parts = date.split("-")
    if len(parts) != 3:
        return False
    if len(parts[0]) != 4 or len(parts[1]) != 2 or len(parts[2]) != 2:
        return False
    if not parts[0].isdigit() or not parts[1].isdigit() or not parts[2].isdigit():
        return False
    month = int(parts[1])
    day = int(parts[2])
    if month < 1 or month > 12 or day < 1 or day > 31:
        return False
    return True

# Keeps asking until the user types a date like 2026-11-01, then returns it
def get_date(prompt):
    date = input(prompt).strip()
    while not is_valid_date(date):
        print("Please type the date as year-month-day, like 2026-11-01.")
        date = input(prompt).strip()
    return date


# Keeps asking until the user types free pour or jigger, in any capital letters
def get_pour_type():
    pour_type = input("Pour type (type free pour or jigger): ").strip().lower()
    while pour_type != "free pour" and pour_type != "jigger":
        print("Please type free pour or jigger.")
        pour_type = input("Pour type (type free pour or jigger): ").strip().lower()
    return pour_type


# Records a sale and that day's ending count, and updates the ounces on hand
def record_sale():
    date = input("Date (YYYY-MM-DD): ")
    if date == "":
        print("Date cannot be blank.")
        return

    name = input("Bottle name: ").strip()
    item = find_item(name)
    if item == "":
        print(name, "is not in the inventory.")
        return

    for sale in sales:
        if sale["date"] == date and sale["item"] == item:
            print(item, "already has a sale recorded on", date)
            return


    pour_type = input("Pour type (free pour or jigger): ").lower()
    if pour_type != "free pour" and pour_type != "jigger":
        print("Pour type must be free pour or jigger.")
        return


    pour_type = get_pour_type()
    if pour_type == "free pour":
        pour_oz = FREE_POUR_OZ
    else:
        pour_oz = JIGGER_OZ
    drinks_sold = get_whole_number("Drinks sold: ", 0, float("inf"))

    oz_start = inventory[item]["oz_on_hand"]
    if drinks_sold * pour_oz > oz_start:
        print("Not enough", item, "on hand. Only", oz_start, "ounces left.")
        return

    print("Ounces at start of day:", oz_start)
    oz_end = get_number("Ounces left at end of day: ")
    if oz_end > oz_start:
        print("Ending ounces cannot be more than", oz_start)
        return

    total_price = round(drinks_sold * inventory[item]["drink_price"], 2)
    inventory[item]["oz_on_hand"] = oz_end

    sale = {"date": date, "item": item, "pour_type": pour_type,
            "drinks_sold": drinks_sold, "total_price": total_price}
    sales.append(sale)

    count = {"date": date, "item": item, "oz_start": oz_start, "oz_end": oz_end}
    counts.append(count)

    print("Sale recorded:", drinks_sold, item, "drinks for $", total_price)
    print(item, "ounces used:", round(oz_start - oz_end, 2),
          "(should be", drinks_sold * pour_oz, ")")
    print(item, "ounces on hand:", inventory[item]["oz_on_hand"])

# Prints each bottle with its cost, drink price, and ounces on hand
def view_inventory():
    print("\n===== Harper's Bar: Current Inventory =====\n")
    for item in inventory:
        details = inventory[item]
        bottles_on_hand = round(details["oz_on_hand"] / BOTTLE_OZ, 1)
        print(item)
        print("   Bottle cost:   ", money(details["bottle_cost"]))
        print("   Drink price:   ", money(details["drink_price"]))
        print("   Ounces on hand:", details["oz_on_hand"], "(about", bottles_on_hand, "bottles)")
    print("\nBottles in inventory:", len(inventory))

# Restocks a bottle that already exists, or adds a new bottle with its details
def add_or_restock():
    name = input("Bottle name (like Titos Vodka): ").strip()
    if name == "":
        print("Bottle name cannot be blank. Nothing was added.")
        return
    if "," in name:
        print("Bottle name cannot have a comma in it. Nothing was added.")
        return

    item = find_item(name)
    if item != "":
        print(item, "costs", money(inventory[item]["bottle_cost"]), "a bottle and sells for",
              money(inventory[item]["drink_price"]), "a drink.")
        bottles = get_whole_number("Bottles to add (whole number, 1 to " + str(MAX_BOTTLES_ADDED) + "): ",
                                   1, MAX_BOTTLES_ADDED)
        ounces = round(bottles * BOTTLE_OZ, 2)
        cost = bottles * inventory[item]["bottle_cost"]
        inventory[item]["oz_on_hand"] = round(inventory[item]["oz_on_hand"] + ounces, 2)
        print("\nRestocked", item + ":", bottles, "bottle(s),", ounces, "oz, for", money(cost) + ".")
        print(item, "now has", inventory[item]["oz_on_hand"], "oz on hand.")
    else:
        print(name, "is a new bottle. Enter its details.")
        bottle_cost = get_number("Bottle cost in dollars (like 24.99): $", 1, MAX_BOTTLE_COST)
        drink_price = get_number("Price of one drink in dollars (like 9.50): $", 1, MAX_DRINK_PRICE)
        bottles = get_whole_number("Bottles to add (whole number, 1 to " + str(MAX_BOTTLES_ADDED) + "): ",
                                   1, MAX_BOTTLES_ADDED)
        ounces = round(bottles * BOTTLE_OZ, 2)
        inventory[name] = {"bottle_cost": round(bottle_cost, 2),
                           "drink_price": round(drink_price, 2),
                           "oz_on_hand": ounces}
        print("\nAdded", name, "to the inventory:", bottles, "bottle(s),", ounces, "oz.")


def record_sale():
    date = get_date("Date of the sale (YYYY-MM-DD, like 2026-11-01): ")

    name = input("Bottle name (like Titos Vodka): ").strip()
    item = find_item(name)
    if item == "":
        print(name, "is not in the inventory. Choose 1 to see the bottle names, or 2 to add it.")
        return

    for sale in sales:
        if sale["date"] == date and sale["item"] == item:
            print(item, "already has a sale recorded on", date + ". Nothing was saved.")
            return

    pour_type = get_pour_type()
    if pour_type == "free pour":
        pour_oz = FREE_POUR_OZ
    else:
        pour_oz = JIGGER_OZ

    oz_start = inventory[item]["oz_on_hand"]
    most_drinks = int(oz_start / pour_oz)
    if most_drinks == 0:
        print("Only", oz_start, "oz of", item, "is on hand. Choose 2 to restock it first.")
        return

    print(item, "has", oz_start, "oz on hand, enough for", most_drinks, pour_type, "drinks.")
    drinks_sold = get_whole_number("Drinks sold (whole number, 1 to " + str(most_drinks) + "): ",
                                   1, most_drinks)

    oz_should_have = round(oz_start - drinks_sold * pour_oz, 2)
    print("\n" + str(drinks_sold), "drinks x", pour_oz, "oz =", drinks_sold * pour_oz, "oz poured.")
    print("The bottle should have", oz_should_have, "oz left.")
    oz_end = get_number("Ounces in the bottle now (0 to " + str(oz_start) + "): ", 0, oz_start)

    difference = round(oz_end - oz_should_have, 2)
    if difference < 0:
        print("The bottle has", -difference, "oz less than it should.")
    elif difference > 0:
        print("The bottle has", difference, "oz more than it should.")
    else:
        print("The bottle matches what it should have.")

    total_price = round(drinks_sold * inventory[item]["drink_price"], 2)
    inventory[item]["oz_on_hand"] = round(oz_end, 2)

    sale = {"date": date, "item": item, "pour_type": pour_type,
            "drinks_sold": drinks_sold, "total_price": total_price}
    sales.append(sale)

    count = {"date": date, "item": item, "oz_start": oz_start, "oz_end": round(oz_end, 2)}
    counts.append(count)

    print("\nSale recorded:", drinks_sold, item, "drinks for", money(total_price) + ".")
    print(item, "has", inventory[item]["oz_on_hand"], "oz left.")


# Finds a bottle in the inventory even if the capital letters are different
# and returns its name, or "" if it is not in the inventory
def find_item(name):
    for item in inventory:
        if item.lower() == name.lower():
            return item
    return ""

