import json

# 1. This function saves our list to a physical file on the computer
def save_data(expense_list):
    with open('expenses.json', 'w') as file:
        json.dump(expense_list, file)

# 2. This function pulls the data back out of the file so we can see it
def load_data():
    try:
        with open('expenses.json', 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        # If the file doesn't exist yet, return an empty list
        return []

def main():
    print("--- My Simple Expense Tracker ---")
    expenses = load_data()

    while True:
        print("\n1. Add Expense")
        print("2. View Total")
        print("3. Exit")
        
        choice = input("Choose an option (1-3): ")

        if choice == '1':
            item = input("What did you buy? ")
            price = float(input("How much did it cost? "))
            
            # Create a dictionary for the new item
            new_entry = {"item": item, "price": price}
            expenses.append(new_entry)
            
            save_data(expenses)
            print("Saved!")

        elif choice == '2':
            total = sum(item['price'] for item in expenses)
            print(f"Total spent: NGN {total:.2f}")

        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()