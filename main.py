
from database import Database
from customer import Customer

db = Database()

while True:

    print("\n===== CUSTOMER MANAGEMENT SYSTEM =====")
    print("1. Add Customer")
    print("2. View Customers")
    print("3. Search Customer")
    print("4. Update Customer")
    print("5. Delete Customer")
    print("6. Exit")
    choice = input("Enter Your Choice: ")

    if choice == "1":

        name = input("Enter Customer Name: ")
        mobile = input("Enter Mobile Number: ")
        city = input("Enter City: ")

        customer = Customer(name, mobile, city)

        details = customer.get_details()

        try:
            db.add_customer(
                details["name"],
                details["mobile"],
                details["city"]
            )

        except Exception as error:
            print("Error:", error)

    elif choice == "2":

        db.view_customers()

    elif choice == "3":

        mobile = input("Enter Mobile Number: ")

        db.search_customer(mobile)


    elif choice == "4":

        old_mobile = input("Enter Existing Mobile Number: ")
        new_mobile = input("Enter New Mobile Number: ")
        new_city = input("Enter New City: ")

        db.update_customer(old_mobile, new_mobile, new_city)

    
    elif choice == "5":

        mobile = input("Enter Mobile Number to Delete: ")

        db.delete_customer(mobile)

    elif choice == "6":

        db.close()
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
