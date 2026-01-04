# import modules
import tkinter as tk
from tkinter import messagebox, Tk, ttk
import pywhatkit as pk

#====================================Page 4- Billing Page============================

def open_billing_page(third_page):
    third_page.destroy()

#====================================Page 3- My Report============================
def open_report_page(next_page):
    next_page.destroy()

    third_page = tk.Tk()
    third_page.geometry("700x500")
    third_page.title("My Report")

    third_page.state('zoomed')
    tk.Label(third_page, text="My Report", font=("Century", 20, "bold")).pack(pady=50)

    table_frame = tk.Frame(third_page)
    table_frame.pack(pady=20)

    headers = ["Tyre No", "Tyre Size", "DOT", "Quantity", "Tyre Rate"]
    for col, h in enumerate(headers):
        tk.Label(table_frame, text=h, font=("Century", 15, "bold"),
                 borderwidth=1, relief="solid", width=20, height=2).grid(row=0, column=col)

    data = [
        ("0311627", "155/60R13 UC6", "2025", 21, 4000),
        ("0311636", "165/70R14 CC6", "2125", 35, 4500),
        ("0311671", "175/60R13 CC6", "2225", 13, 4800),
        ("0311689", "175/60R14 UC6", "2325", 20, 5000),
        ("0311656", "185/60R14 UC6", "2425", 35, 5500),
        ("0377289", "195/60R16 UC6", "4625", 12, 6000),
        ("0468294", "205/60R17 UC6", "3325", 17, 6500),
        ("0903845", "255/55R14 UC6", "3525", 40, 7000),
    ]

    for r, row in enumerate(data, start=1):
        for c, value in enumerate(row):
            tk.Label(table_frame, text=value, font=("Century", 11),
                     borderwidth=1, relief="solid", width=20, height=2).grid(row=r, column=c)

    tk.Button(third_page, text="Billing Page", font=("Century", 12, "bold"),
                  bg="white", command=lambda: open_billing_page(third_page)) \
            .pack(pady=20)

    third_page.mainloop()

#====================================Page 2- Stock Items============================

def open_next_page():
    root.destroy() #Close login window
    next_page = tk.Tk() #2nd page
    next_page.title("Stock Item")
    next_page.geometry("700x500")
    # Make fullscreen
    next_page.state('zoomed')

    label = (tk.Label(next_page,
                     text="Number of Stock Items",fg="black",
                     font=("Century", 20,"bold")).
             place(x=680, y=150))


    center_frame = tk.Frame(next_page)
    center_frame.pack(expand=True)


    table = tk.Frame(center_frame, bg="#d9d9d9")
    table.pack()


    headers = ["Item", "Count"]
    for i, header in enumerate(headers):
        (tk.Label(table, text=header, font=("Century", 15, "bold"),
              width=25, height=3).
        grid(row=0, column=i, padx=1, pady=1))


    data = [
        ("Car Tyres", 1000),
        ("Lorry Tyres", 1000),
        ("Total", 2000)
    ]
    for row_num, row_data in enumerate(data, start=1):
        for col_num, value in enumerate(row_data):
            (tk.Label(table, text=value, font=("Century", 12),
                 bg="white", width=25, height=3).
            grid(row=row_num, column=col_num, padx=1, pady=1))

    tk.Button(next_page, text="Report Page", font=("Century", 12, "bold"),
              bg="white", command=lambda: open_report_page(next_page)) \
        .pack(pady=20)

    next_page.mainloop()

#====================================Page 1- Login page============================

def login():
    username = name_entry.get()
    password = pass_entry.get()

    if username == "admin" and password == "1234":
        open_next_page()
    else:
        messagebox.showerror("Login Failed", "Invalid Login")


root = tk.Tk()

root.state('zoomed')
root.title("Login Page")
root.geometry("700x500")


Label=(tk.Label(root, text="Tire Tracking System",font=("Century", 20, "bold"),fg="black",border=0).place(x=730, y=100))
Label=(tk.Label(root, text="User Authentication Page",font=("Century", 20, "bold"),fg="black").place(x=680, y=200))


Label=(tk.Label(root, text="Username:", font=("Century", 12,"bold"), fg="black")
       .place(x=700, y=350))
name_entry = tk.Entry(root, font=("Century", 12))
name_entry.place(x=900, y=350)


Label=(tk.Label(root, text="Password:", font=("Century", 12,"bold"), fg="black")
       .place(x=700, y=450))
pass_entry = tk.Entry(root, show="*",font=("Arial", 12))
pass_entry.place(x=900, y=450)


btn_login = tk.Button(root, text="Login", font=("Century", 12,"bold"), bg="white", command=login)
btn_login.pack(pady=15)
btn_login.place(x=800, y=580)

btn_cancel = tk.Button(root, text="Cancel", font=("Century", 12,"bold"), bg="white", command=root.destroy)
btn_cancel.pack(pady=15)
btn_cancel.place(x=1000, y=580)

root.mainloop()
from demo_project import *
import demo_project

