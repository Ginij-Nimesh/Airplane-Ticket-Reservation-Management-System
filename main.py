import mysql.connector as m

mydb = m.connect(
    host="localhost",
    user="root",
    password="root123",
    database="project"
)
c = mydb.cursor()

ticket_price = 0.0
total_food_price = 0.0
luggage_price = 0.0
ch_class = ""


def register_cust():
    L = []
    name = input("\nEnter name: ")
    addr = input("Enter address: ")
    date = input("Enter date of journey: ")
    destin = input("Enter destination: ")
    u_id = int(input("Enter unique id: "))
    L = [name, addr, date, destin, u_id]
    query = "insert into data(custname,addr,journeydate,destination,uid)values(%s,%s,%s,%s,%s);"
    c.execute(query, L)
    mydb.commit()
    print()


def update_data():
    id_search = int(input("\nEnter the UID: "))
    new_name = input("Enter new Customer Name: ")
    new_addr = input("Enter new Address: ")
    new_destin = input("Enter new Destination: ")
    new_date = input("Enter new Journey Date: ")

    L1 = [new_name, new_addr, new_date, new_destin, id_search]
    query1 = "delete from data where uid=%s;"
    query2 = "insert into data(custname,addr,journeydate,destination,uid)values(%s,%s,%s,%s,%s);"
    c.execute(query1, (id_search,))
    c.execute(query2, L1)
    mydb.commit()
    print()


def view_classtype():
    query = "select * from classtype;"
    c.execute(query)
    result_class = c.fetchall()
    for i in result_class:
        print(i)
    print()


def t_price():
    global ch_class
    global ticket_price
    ch_price = int(input("""\nAvailable Classes
(1)First Class - Rs 6000/-
(2)Business Class -Rs 4000/-
(3)Economy Class - Rs 2000/-
 Enter Your Choice:"""))
    num = int(input("\nEnter the number of passengers: "))
    if ch_price == 1:
        print("Opted First class")
        ch_class = "First Class"
        ticket_price = 6000.0 * num
    elif ch_price == 2:
        print("Opted Business class")
        ch_class = "Business Class"
        ticket_price = 4000.0 * num
    elif ch_price == 3:
        print("Opted Economy class")
        ch_class = "Economy Class"
        ticket_price = 2000.0 * num
    else:
        print("INVALID CLASS!")
    print("Total Ticket Price Rs", ticket_price, "\n")


def food_menu():
    global total_food_price
    query = "select * from food;"
    c.execute(query)
    result_food = c.fetchall()
    for i in result_food:
        print(i)
    p_food = 0.0
    ch_food = int(input("""Enter
1 to choose the item
2 to close the food menu
"""))
    if ch_food == 1:
        ch_item = int(input("\nEnter the serial number of item to buy: "))
        if ch_item == 1:
            print("You selected Tea")
            quantity = int(input("Enter quantity: "))
            p_food = 30.0 * quantity
        elif ch_item == 2:
            print("You selected Coffee")
            quantity = int(input("Enter quantity: "))
            p_food = 40.0 * quantity
        elif ch_item == 3:
            print("You selected Coldrink")
            quantity = int(input("Enter quantity: "))
            p_food = 40.0 * quantity
        elif ch_item == 4:
            print("You selected Milk")
            quantity = int(input("Enter quantity: "))
            p_food = 20.0 * quantity
        elif ch_item == 5:
            print("You selected Samosa")
            quantity = int(input("Enter quantity: "))
            p_food = 20.0 * quantity
        elif ch_item == 6:
            print("You selected Noodles")
            quantity = int(input("Enter quantity: "))
            p_food = 50.0 * quantity
        elif ch_item == 7:
            print("You selected Sandwich")
            quantity = int(input("Enter quantity: "))
            p_food = 20.0 * quantity
        elif ch_item == 8:
            print("You selected Kachori")
            quantity = int(input("Enter quantity: "))
            p_food = 20.0 * quantity
        elif ch_item == 9:
            print("You selected Veg Thali")
            quantity = int(input("Enter quantity: "))
            p_food = 250.0 * quantity
        elif ch_item == 10:
            print("You selected Non Veg Thali")
            quantity = int(input("Enter quantity: "))
            p_food = 250.0 * quantity
        elif ch_item == 11:
            print("You selected Mix Thali")
            quantity = int(input("Enter quantity: "))
            p_food = 300.0 * quantity
        else:
            print("INVALID!")
        total_food_price += p_food
        print("Food Bill: ", total_food_price, "\n")


def bill_luggage():
    global luggage_price
    print("""\nEnter 1 to see luggage rate details
 2 to input weight of luggage""")
    ch_luggage = int(input("Enter your choice:"))
    if ch_luggage == 1:
        query = "select * from luggage"
        c.execute(query)
        result_luggage = c.fetchall()
        for i in result_luggage:
            print(i, "\n")
    if ch_luggage == 2:
        weight = int(input("\nEnter weight of your lugage: "))
        luggage_price = weight * 1000.0
        print("Luggage Bill:", luggage_price, "\n")


def details():
    uid = int(input("\nEnter Unique ID:"))
    query = "select * from data"
    c.execute(query)
    result_details = c.fetchall()
    for i in result_details:
        if i[4] == uid:
            print(i)
            total_amount = ticket_price + total_food_price + luggage_price
            print("Class Type -", ch_class)
            print("Ticket Bill -", ticket_price)
            print("Food Bill -", total_food_price)
            print("Luggage Bill -", luggage_price, "\n")
            print("Total Amount -", total_amount, "\n")
            print("Thank you for travelling with us!. Have a safe journey")


def Airway_menu():
    print("\nWELCOME TO AIR TICKET RESERVATION")
    print("(1)To enter customer data")
    print("(2)To update the details")
    print("(3)To view class types")
    print("(4)For ticket amount")
    print("(5)To see food menu")
    print("(6)To see luggage bill")
    print("(7)To see complete bill")
    print("(8)To exit", "\n")
    ch_menu = int(input("Enter your choice: "))
    if ch_menu == 1:
        register_cust()
    elif ch_menu == 2:
        update_data()
    elif ch_menu == 3:
        view_classtype()
    elif ch_menu == 4:
        t_price()
    elif ch_menu == 5:
        food_menu()
    elif ch_menu == 6:
        bill_luggage()
    elif ch_menu == 7:
        details()
    elif ch_menu == 8:
        exit()
    else:
        print("INVALID CHOICE!", "\n", "\n")


while True:
    Airway_menu()
