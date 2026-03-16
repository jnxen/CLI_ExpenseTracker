import json
from ai_categorizer import expense_category

menu = """
What would you like to do?

type the letter of you choice

"a" To ADD EXPENSES
"b" To VIEW EXPENSES
"c: To REMOVE ITEMS
"d" To VIEW TOTAL
"e" To EXIT

"""
start_menu = """

Would you like to start the Program?

Yes
or
No

"""


print(start_menu)
start_choice = input(">>> ").strip().lower()

try:
    with open("expenses.json", "r") as file:
        expenses = json.load(file)
except:
    expenses = []

if start_choice == "yes":
    while True:
        print(menu)
        choice = input(">>> ").strip().lower()
        if choice == "a":

            while True:
                add = input(
                    "Add expenses right? or would you like to go back? is Yes type \"y\" and for No type \"n\":  ")
                if add == "y":
                    item = input("Item here: ")
                    amount = int(input("amount here: "))
                    category = expense_category(item)

                    expenses.append({
                        "item": item,
                        "amount": amount,
                        "category": category
                    })
                    with open("expenses.json", "w") as file:
                        json.dump(expenses, file, indent=4)
                        continue
                elif add == "n":
                    print("then go back")
                    break
                else:
                    print("out of the choices")

        elif choice == "b":
            while True:
                user_view = input(
                    "Would you want to view all items on your list?y/n: \n").strip().lower()
                if user_view == "y":
                    view_choices = input(
                        "Would you want to see the list or just by category? type L for all of the list and C for category: \n").strip().lower()
                    if view_choices == "l":
                        if not expenses:
                            print("\nno expenses yet")
                        else:
                            print("\nYOUR EXPENSES\n")

                            for i, expense in enumerate(expenses, start=1):
                                item = expense["item"]
                                amount = expense["amount"]
                                category = expense["category"]
                                print(
                                    f"{i}. {item} - {amount} php - {category}")
                    if view_choices == "c":
                        category_choice = input(
                            "Which category you want me to show: \n").strip().capitalize()

                        if not expenses:
                            print("Item not exist yet")
                            continue

                        for expense in expenses:
                            found = False

                            if category_choice == expense["category"]:
                                print(
                                    f'{expense["item"]} - {expense["amount"]}')
                                found = True
                        if not found:
                            print(f"{category_choice} is not on the system")

                elif user_view == "n":
                    print("let me assist you to the door...")
                    break
                else:
                    print("not on the choices")
                    continue

        elif choice == "c":
            while True:
                removing_choices = """
Would you want to remove an item or the list itself?

Type "1" if you only want to delete specific items
Type "2" if you want to delete all items
Type "3" if you want to go back

"""
                print(removing_choices)
                user_rem = int(input(">>> "))
                if user_rem == 1:
                    if not expenses:
                        print("theres no item to remove")
                        continue

                    print("\n Expenses \n")

                    for i, expense in enumerate(expenses, start=1):
                        print(
                            f"{i}. {expense['item']} - {expense['amount']}\n")
                    try:
                        remove_items = int(
                            input("Which item would you like to remove?type its corresponding number: "))
                        removed = expenses.pop(remove_items - 1)

                        print(f"\n{removed["item"]} is removed")

                    except ValueError:
                        print("Type some numbers")
                    except IndexError:
                        print("Invalid Number")

                    with open("expenses.json", "w") as file:
                        json.dump(expenses, file, indent=4)

                elif user_rem == 2:
                    confirm = input(
                        "are you sure to delete the whole list? Yes or No: ").strip().lower()
                    if confirm == "yes":
                        expenses.clear()
                        print("\nthe list is now empty\n")

                    with open("expenses.json", "w") as file:
                        json.dump(expenses, file, indent=4)
                        break

                    if confirm == "no":
                        print("then go back")
                        break
                elif user_rem == 3:
                    print("then go back")
                    break
                else:
                    print("choose again")

        elif choice == "d":
            if not expenses:
                print("\nno expenses yet")

            total = sum(expense["amount"] for expense in expenses)
            print(total)

        elif choice == "e":
            print("that's the exit....goodbye")
            break
        else:
            print("thats not one of the choices!")
else:
    print("nothing else here......")
