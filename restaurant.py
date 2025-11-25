import time

class RestaurantSystem:
    def __init__(self):
        # Menu stored with item numbers
        self.food_items = {
            1: {"itemName": "Masala Dosa", "itemCost": 80},
            2: {"itemName": "Veg Biryani", "itemCost": 150},
            3: {"itemName": "Paneer Butter Masala", "itemCost": 180},
            4: {"itemName": "Butter Naan", "itemCost": 30},
            5: {"itemName": "Cold Coffee", "itemCost": 60}
        }

        # List to store all orders
        self.every_order = []

    def display_menu(self):
        print("\n----- MENU CARD -----")
        for num in self.food_items:
            item_info = self.food_items[num]
            print(str(num) + ". " + item_info["itemName"] + " - ₹" + str(item_info["itemCost"]))
        print()

    def take_new_order(self):
        order_dict = {}
        keep_going = True

        while keep_going:
            self.display_menu()

            try:
                user_pick = int(input("Type item number to order (0 to stop): "))
            except:
                print("Please enter a number only.\n")
                continue

            if user_pick == 0:
                keep_going = False
                continue

            if user_pick not in self.food_items:
                print("That item doesn't exist, try again.\n")
                continue

            try:
                qty = int(input("How many plates?: "))
            except:
                print("Enter quantity in numbers only.\n")
                continue

            if qty < 1:
                print("Quantity must be at least 1.\n")
                continue

            # Add or update quantity
            if user_pick in order_dict:
                order_dict[user_pick] = order_dict[user_pick] + qty
            else:
                order_dict[user_pick] = qty

        if len(order_dict) == 0:
            print("You did not order anything.")
            return

        print("\nOrder taken successfully.\n")

        # Store this order
        self.every_order.append(order_dict)

        # Bill generation
        self.print_bill(order_dict)

        # Save in file
        self.save_in_file(order_dict)

    def print_bill(self, order_stuff):
        print("------- BILL -------")
        final_amount = 0

        for item_no in order_stuff:
            item_obj = self.food_items[item_no]
            item_name = item_obj["itemName"]
            item_price = item_obj["itemCost"]
            qty = order_stuff[item_no]

            line_total = item_price * qty
            final_amount = final_amount + line_total

            print(item_name + " x " + str(qty) + " = ₹" + str(line_total))

        print("Total Payable: ₹" + str(final_amount))
        print("---------------------\n")

    def see_all_orders(self):
        if len(self.every_order) == 0:
            print("\nNo orders placed till now.\n")
            return

        print("\n----- ORDER HISTORY -----")
        counter = 1
        for order_obj in self.every_order:
            print("\nOrder " + str(counter) + ":")
            for item_no in order_obj:
                print(self.food_items[item_no]["itemName"] + " x " + str(order_obj[item_no]))
            counter += 1
        print()

    def save_in_file(self, order_saved):
        try:
            f = open("data.txt", "a")
            f.write("Order taken at " + str(time.ctime()) + ":\n")
            for i in order_saved:
                f.write(self.food_items[i]["itemName"] + " x " + str(order_saved[i]) + "\n")
            f.write("\n")
            f.close()
        except:
            print("Error saving the order to file.")


def main():
    system_obj = RestaurantSystem()

    while True:
        print("======== RESTAURANT SYSTEM ========")
        print("1. Show Menu")
        print("2. Take Order")
        print("3. View All Orders")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            system_obj.display_menu()
        elif choice == "2":
            system_obj.take_new_order()
        elif choice == "3":
            system_obj.see_all_orders()
        elif choice == "4":
            print("Closing system.")
            break
        else:
            print("Invalid input, try again.\n")


if __name__ == "__main__":
    main()