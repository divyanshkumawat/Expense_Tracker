import json

try:
    with open("expenses.json", "r") as f:
        items = json.load(f)
except (FileNotFoundError, json.JSONDecodeError):
    items = []

while True:
    print("\n--- Expense Tracker Menu ---")
    print("1. Add Items")
    print("2. Delete Items")
    print("3. Display Items")
    print("4. Exit")

    options = input("Choose an option (1-4): ").strip()

    # 1. Add Items
    if options == "1":
        while True:
            user_input = input("\nEnter item name (or type 'back' for menu): ").strip()
            if user_input.lower() == "back":
                break
            if user_input == "":
                print("Item name cannot be blank.")
                continue

            qty_input = input("Enter quantity: ").strip()
            if qty_input == "":
                print("Quantity cannot be blank.")
                continue
            try:
                qty = int(qty_input)
                if qty <= 0:
                    print("Quantity must be greater than 0.")
                    continue
            except ValueError:
                print("Please enter a valid number for quantity.")
                continue

            price_input = input("Enter price per item: ").strip()
            if price_input == "":
                print("Price cannot be blank.")
                continue
            try:
                price = float(price_input)
                if price <= 0:
                    print("Price must be greater than 0.")
                    continue
            except ValueError:
                print("Please enter a valid number for price.")
                continue

            item_total = qty * price
            items.append({
                "item": user_input,
                "qty": qty,
                "price": price,
                "total": item_total
            })
            print(f"'{user_input}' added successfully! ({qty} x {price} = {item_total})")

    # 2. Delete Items (single, multiple like 1,3, or 'all')
    elif options == "2":
        if len(items) == 0:
            print("The list is empty. Add items before deleting.")
            continue

        for idx, j in enumerate(items, start=1):
            print(f"{idx} - {j['item']} | Qty: {j['qty']} x {j['price']} = {j['total']}")

        choice_input = input("\nEnter item numbers to delete (e.g. 1,3), 'all', or 'back': ").strip().lower()

        if choice_input == "back":
            continue
        elif choice_input == "all":
            items.clear()
            print("All items deleted successfully.")
        else:
            try:
                raw_nums = [int(x.strip()) for x in choice_input.split(",")]
                unique_nums = sorted(set(raw_nums), reverse=True)

                deleted_names = []
                for num in unique_nums:
                    if 1 <= num <= len(items):
                        removed = items.pop(num - 1)
                        deleted_names.append(removed["item"])
                    else:
                        print(f"Item number {num} does not exist. Skipped.")

                if deleted_names:
                    print("Deleted:", ", ".join(deleted_names))
            except ValueError:
                print("Invalid format. Enter numbers separated by commas (e.g. 1,2).")

    # 3. Display Items
    elif options == "3":
        if len(items) == 0:
            print("No items to display yet.")
        else:
            print("\n--- Your Expenses ---")
            grand_total = 0
            for idx, j in enumerate(items, start=1):
                print(f"{idx} - {j['item']} | Qty: {j['qty']} x {j['price']} = {j['total']}")
                grand_total += j["total"]
            print(f"Grand Total: {grand_total}")

    # 4. Exit & Save
    elif options == "4":
        with open("expenses.json", "w") as f:
            json.dump(items, f, indent=2)
        print("Data saved to expenses.json. Goodbye!")
        break

    else:
        print("Invalid choice. Please choose a number from 1 to 4.")