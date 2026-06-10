
# ========The beginning of the class==========
class Shoe:

    def __init__(self, country, code, product, cost, quantity):
        self.country = country
        self.code = code
        self.product = product
        self.cost = cost
        self.quantity = quantity
        '''
        In this function, you must initialise the following attributes:
            ● country,
            ● code,
            ● product,
            ● cost, and
            ● quantity.
        '''
    def get_cost(self):
        return self.cost
        '''
        Add the code to return the cost of the shoe in this method.
        '''

    def get_quantity(self):
        return self.quantity
        '''
        Add the code to return the quantity of the shoes.
        '''

    def __str__(self):
        return (
            f"{self.product} ({self.code}): {self.quantity} in stock.\n"
            f"Price: R{self.cost:.2f}\n"
            f"Branch: {self.country}\n"
        )
        '''
        Add a code to returns a string representation of a class.
        '''


# =============Shoe list===========
'''
The list will be used to store a list of objects of shoes.
'''
shoe_list = []


# ==========Functions outside the class==============
def read_shoes_data():
    try:
        with open("inventory.txt", "r", encoding="utf-8") as inv:
            next(inv)
            for line in inv:
                temp = line.strip().split(',')
                # Skips lines with less than 5 values
                if len(temp) < 5:
                    continue
                shoe_list.append(
                    Shoe(temp[0], temp[1], temp[2],
                         int(temp[3]), int(temp[4]))
                )
    except FileNotFoundError:
        print("Error: inventory.txt not found.")
    except ValueError as e:
        print(f"Error: Invalid data format in line - {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")

    return shoe_list
    '''
    This function will open the file inventory.txt
    and read the data from this file, then create a shoes object with this data
    and append this object into the shoes list. One line in this file
    represents data to create one object of shoes. You must use the try-except
    in this function for error handling. Remember to skip the first line using
    your code.
    '''


def capture_shoes():
    country = input("Enter country: ")
    code = input("Enter code: ")
    product = input("Enter product name: ")
    cost = int(input("Enter cost: "))
    quantity = int(input("Enter quantity: "))

    shoe = Shoe(country, code, product, cost, quantity)
    shoe_list.append(shoe)
    print("Shoe added successfully.")
    '''
    This function will allow a user to capture data
    about a shoe and use this data to create a shoe object
    and append this object inside the shoe list.
    '''


def view_all():
    for shoe in shoe_list:
        print(shoe.__str__())
    '''
    This function will iterate over the shoes list and
    print the details of the shoes returned from the __str__
    function. Optional: you can organise your data in a table format
    by using Python's tabulate module.
    '''


def re_stock():
    if not shoe_list:
        print("No shoes in inventory.")
        return

    # Find shoe with lowest quantity
    # https://stackoverflow.com/questions/74508103/use-min-max-functions-on-objects-list
    lowest_shoe = min(shoe_list, key=lambda s: s.quantity)

    print(f"Lowest stock: {lowest_shoe}")

    # Ask user to restock
    restock = input("Do you want to restock? (yes/no): ").lower()
    if restock == "yes":
        try:
            add_quantity = int(input("Quantity to add: "))
            lowest_shoe.quantity += add_quantity
            print(f"Updated stock: {lowest_shoe.quantity}")

            # Update file (simplified - requires full file rewrite)
            with open("inventory.txt", "w", encoding="utf-8") as inv:
                inv.write("Country,Code,Product,Cost,Quantity\n")
                for shoe in shoe_list:
                    inv.write(
                        f"{shoe.country},{shoe.code},{shoe.product},"
                        f"{shoe.cost},{shoe.quantity}\n"
                    )

        except ValueError:
            print("Invalid quantity entered.")
    '''
     This function finds the shoe with the lowest quantity,
     offers to restock it, and updates the inventory file.
    '''


def search_shoe():
    shoe_code = input("Enter shoe code: ")
    found_shoe = None
    for shoe in shoe_list:
        if shoe.code == shoe_code:
            found_shoe = shoe
            break

    if found_shoe:
        print(f"\n {found_shoe}")
    else:
        print("Shoe not found.")
    '''
     This function will search for a shoe from the list
     using the shoe code and return this object so that it will be printed.
    '''


def value_per_item():
    for shoe in shoe_list:
        value = shoe.cost * shoe.quantity
        print(f"Total value of {shoe.product} ({shoe.code}): R{value:.2f}")
    '''
    This function will calculate the total value for each item.
    Please keep the formula for value in mind: value = cost * quantity.
    Print this information on the console for all the shoes.
    '''


def highest_qty():
    if not shoe_list:
        print("No shoes in inventory.")
        return

    # Find shoe with highest quantity
    highest_shoe = max(shoe_list, key=lambda s: s.quantity)

    # Print as being for sale
    print(f"{highest_shoe.product} ({highest_shoe.code}) is for sale!")
    '''
    Write code to determine the product with the highest quantity and
    print this shoe as being for sale.
    '''


# ==========Main Menu=============
'''
Create a menu that executes each function above.
This menu should be inside the while loop. Be creative!
'''
while True:
    print(
        "\n--- Shoe Inventory Menu ---\n"
        "1. Read shoes data\n"
        "2. Capture new shoe\n"
        "3. View all shoes\n"
        "4. Re-stock lowest quantity\n"
        "5. Search shoe by code\n"
        "6. Calculate value per item\n"
        "7. Show product for sale (highest quantity)\n"
        "8. Exit\n"
    )

    choice = input("Enter your choice (1-8): ").strip()

    if choice == "1":
        read_shoes_data()
    elif choice == "2":
        capture_shoes()
    elif choice == "3":
        view_all()
    elif choice == "4":
        re_stock()
    elif choice == "5":
        search_shoe()
    elif choice == "6":
        value_per_item()
    elif choice == "7":
        highest_qty()
    elif choice == "8":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
