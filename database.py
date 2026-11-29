
import sqlite3

class Database:

    def __init__(self):
        self.conn = sqlite3.connect("customer.db", check_same_thread=False)
        self.cursor = self.conn.cursor()

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            mobile TEXT UNIQUE NOT NULL,
            city TEXT NOT NULL
        )
        """)

        self.conn.commit()
        print("Database Connected Successfully!")

    
    def add_customer(self, name, mobile, city):

        try:
            if not mobile.isdigit():
                raise ValueError("Mobile Number must contain only digits!")

            if len(mobile) != 10:
                raise ValueError("Mobile Number must be 10 digits!")

            if name.strip() == "" or city.strip() == "":
                raise ValueError("Name and City cannot be empty!")

            self.cursor.execute("""
            INSERT INTO customers (name, mobile, city)
            VALUES (?, ?, ?)
            """, (name, mobile, city))

            self.conn.commit()
            print("Customer Added Successfully!")

        except ValueError as error:
            print("Validation Error:", error)

        except sqlite3.IntegrityError:
            print("Mobile Number Already Exists!")

    def view_customers(self):

        self.cursor.execute("SELECT * FROM customers")
        records = self.cursor.fetchall()

        for record in records:
            print(record)

    
    def search_customer(self, mobile):

        self.cursor.execute("""
        SELECT * FROM customers
        WHERE mobile = ?
        """, (mobile,))

        record = self.cursor.fetchone()

        if record:
            print("Customer Found!")
            print("ID:", record[0])
            print("Name:", record[1])
            print("Mobile:", record[2])
            print("City:", record[3])

        else:
            print("Customer Not Found!")


    
    def update_customer(self, old_mobile, new_mobile, new_city):

        try:
            if not new_mobile.isdigit():
                raise ValueError("Mobile Number must contain only digits!")

            if len(new_mobile) != 10:
                raise ValueError("Mobile Number must be 10 digits!")

            if new_city.strip() == "":
                raise ValueError("City cannot be empty!")

            self.cursor.execute("""
            UPDATE customers
            SET mobile = ?, city = ?
            WHERE mobile = ?
            """, (new_mobile, new_city, old_mobile))

            self.conn.commit()

            if self.cursor.rowcount > 0:
                print("Customer Updated Successfully!")
            else:
                print("Customer Not Found!")

        except ValueError as error:
            print("Validation Error:", error)

        except sqlite3.IntegrityError:
            print("This Mobile Number Already Exists!")


    def delete_customer(self, mobile):

        self.cursor.execute("""
        DELETE FROM customers
        WHERE mobile = ?
        """, (mobile,))

        self.conn.commit()

        if self.cursor.rowcount > 0:
            print("Customer Deleted Successfully!")
        else:
            print("Customer Not Found!")


    def close(self):
        self.conn.close()
        print("Database Connection Closed!")
