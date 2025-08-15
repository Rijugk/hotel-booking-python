import csv
import random
import mysql.connector as m
from datetime import date
from datetime import datetime
from config import db_config

print("-"*20,"Welcome to Royal Enclave","-"*20)
print(" "*12,"Where luxury becomes a timeless memory.")
print()

#functions
def about():
    print('''A plush property in Bangalore offering high-end dining, comfortable stay, and smart amenities.
           Location: 2275, Tumkur Mn Rd, Yeshwanthpur Industrial Area, Phase 1, Yeshwanthpur, Bangaluru, Karnataka 56002
           Landmarks:
           \tWorld Trade Centre - 2.6km
           \tISKON Bangalore - 3.2km
           \tGoraguntepalya Metro Station - 60.0 m''')
    print("Amenities:\n\tFree Breakfast\n\tFree Wifi\n\tPets Friendly\n\tSwimming pool\n\tSpa and Jacuzzi")

def booking_details():
    global room
    global r
    fields = ["Sl no.","Rooms","Price"]
    rows = [
        {"Sl no.":"1","Rooms":"Single bed","Price":"Rs2050/day"},
        {"Sl no.":"2","Rooms":"Double bed","Price":"Rs2500/day"},
        {"Sl no.":"3","Rooms":"Triple","Price":"Rs3100/day"},
        {"Sl no.":"4","Rooms":"Junior Suite","Price":"Rs3700/day"},
        {"Sl no.":"5","Rooms":"Deluxe","Price":"Rs4900/day"},
        {"Sl no.":"6","Rooms":"Presidential Suite","Price":"Rs6500/day"},
    ]
    with open("room_details.csv","w") as file:
        writer = csv.DictWriter (file,fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    with open("room_details.csv","r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            print(row["Sl no."],row["Rooms"],"--->","Price:",row["Price"])
    print("Additional Rs600 per person")
    room = int(input("Select the room of your choice(index):"))
    room2 = str(room)
    print(f"User selected room index: {room}")
    for row in rows:
        if row["Sl no."]==room2:
            r=row["Rooms"]

def details():
    global fname, lname, email, phone, ppl, checkin, duration
    fname=input("First name:")
    lname=input("Last name:")
    email=input('Email:')
    phone=int(input('Mobile no.:'))
    ppl=int(input('Number of people staying:'))
    checkin=input('Check in date (YYYY-MM-DD):')
    today = datetime.today().date()

    while True:
        try:
            check_in_date = datetime.strptime(checkin,"%Y-%m-%d").date()
            if check_in_date<today:
                print("Check-in date is invalid")
                checkin=input("Check in date(YYYY-MM-DD):")
            else:
                break
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD.")
            checkin=input("Check in date (YYYY-MM-DD):")

    duration=int(input("Duration of stay (nights):"))
    return fname, lname, email, phone, ppl, checkin, duration

def p(room):
    if room==1:
        price=2050
    elif room==2:
        price=2500
    elif room==3:
        price=3100
    elif room==4:
        price=3700
    elif room==5:
        price=4900
    elif room==6:
        price=6500
    return price

def connectivity():
    global bno, fname, lname, email, phone, ppl, checkin, duration, r, price, mode
    con = m.connect (**db_config)
    cur = con.cursor()
    q1 = "insert into details (Booking_no, First_name, Last_name, Email_ID, Contact_no, Number_of_ppl, Check_in_date, Check_out_date) values(%s,%s,%s,%s,%s,%s,%s,date_add(%s,interval %s day));"
    cur.execute (q1,(bno,fname,lname,email,phone,ppl,checkin,checkin,duration))
    con.commit()
    q2 = "insert into rooms (booking_no,Room,Price,Date_of_booking,Mode_of_payment) values(%s,%s,%s,curdate(),%s);"
    cur.execute (q2,(bno,r,price,mode))
    con.commit()
    con.close()

#main
input("Press Enter to display the menu")
print()
print('''1. About Royal Enclave
2. Book a room
3.Manage your bookings
4. Have a doubt? Contact us''')
print()

while True:
    hotel = input("Select the appropriate option or press enter to exit:")

    #about
    if hotel=="1":
        about()

    #book a room
    elif hotel=="2":
        booking_details()
        print()
        print("-------Enter your details below-------")
        details()
        print()
        price = p(room)
        total = price*duration + (max(0, ppl-1)*600)
        print("Total room price = price*number of nights+(extra people*600)")
        print("Total cost: Rs",total)
        print()
        confirm = input("Please confirm your booking and details(y/n):")
        if confirm.lower()=="y":
            mode = input("Enter mode of payment:")
            x = input("Confirm payment?(y/n):")
            print()
            if x.lower()=="y":
                print("PAYMENT CONFIRMED")
                bno = random.randint(10000,99999)
                print(bno,"is your booking number. Please do not lose or share this number with anyone.")
                connectivity()
            else:
                print("Booking cancelled :(")
        else:
            print()
            print("Booking cancelled :(")

    #manage your bookings
    elif hotel=="3":
        print()
        n=int(input("Enter your booking number:"))
        con=m.connect(**db_config)
        cur=con.cursor()
        q = "select details.booking_no, first_name, last_name, email_id, contact_no, number_of_ppl, check_in_date, check_out_date, room, concat('Rs. ',price), mode_of_payment, date_of_booking from details,rooms where details.booking_no=rooms.booking_no and details.booking_no=%s;"
        cur.execute(q,(n,))
        data=cur.fetchall()
        for i in data:
            row=[]
            for item in i:
                if isinstance(item,date):
                    row.append(str(item))
                else:
                    row.append(item)
            tuple(row)
            print ("Booking number:",row[0],"\nName:",row[1],row[2],"\nEmail ID:",row[3],"\nContact:",row[4],"\nPeople staying:",row[5],"\nDate of booking:",row[11],"\nCheck in date:",row[6], "\nCheck out date",row[7],"\nRoom:",row[8],"\nPrice:",row[9],"\nMode of payment:",row[10])
        
        con.close()

    #contact details
    elif hotel=="4":
        print("Contact number: 1-800-419-6444")
        print("Email ID: royalenclaveblr@gmail.com")
    else:
        print ("***EXIT***")
        break