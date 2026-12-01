# Harper's Bar Pour Cost and Inventory Tracker: run this file to start the app
import bar
import reports_graphs
import simulation

# Prints the app title and the numbered menu choices
def show_menu():
    print("\n--- Harper's Bar Pour Cost and Inventory Tracker ---")
    print("1. View Inventory")
    print("2. Restock Bottle")
    print("3. Record a day's sale")
    print("4. Inventory Comparison ")
    print("5. Flag when inventory vs sales are different")
    print("6. Pour cost reports with charts")
    print("7. Run 30-day simulation")
    print("8. Save and exit")
    print("9. Exit without saving")

bar.load_inventory()
bar.load_sales()
bar.load_counts()

running = True

while running:
    show_menu()
    choice = input("Choose an option (1-9): ")

    if choice == "1":
        bar.view_inventory()
    elif choice == "2":
        bar.add_or_restock()
    elif choice == "3":
        bar.record_sale()
    elif choice == "4":
        reports_graphs.inventory_comparison()
    elif choice == "5":
        reports_graphs.flag_differences()
    elif choice == "6":
        reports_graphs.pour_cost_report()
        reports_graphs.pour_cost_charts()
    elif choice == "7":
        print("All free pour:", simulation.simulate_night(0))
        print("All jigger:   ", simulation.simulate_night(100))
        simulation.run_simulation()
    elif choice == "8":
        bar.save_inventory()
        bar.save_sales()
        bar.save_counts()
        print("\nInventory, sales, and counts saved to the CSV files. Goodbye!")
        running = False
    elif choice == "9":
        answer = input("Exit without saving? Anything you entered this time will be lost. Type yes to exit: ")
        if answer.strip().lower() == "yes":
            print("\nNothing was saved. The CSV files were not changed. Goodbye!")
            running = False
        else:
            print("\nOK, staying in the app. Nothing was lost.")
    else:
        print("\nThat is not a menu option. Please enter a number from 1 to 9.")
else:
        print("Please enter 1, 2, 3, 4, 5, 6, 7, 8 or 9.")
