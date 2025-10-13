import sqlite3
from tkinter import Tk, Toplevel, Label, Entry, Button, StringVar, IntVar, Listbox, END

# Database setup
conn = sqlite3.connect('sales.db')
c = conn.cursor()

c.execute('''
CREATE TABLE IF NOT EXISTS sales_people (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL
)
''')

c.execute('''
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price REAL NOT NULL
)
''')

c.execute('''
CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sales_person_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    FOREIGN KEY(sales_person_id) REFERENCES sales_people(id),
    FOREIGN KEY(product_id) REFERENCES products(id)
)
''')
conn.commit()

def add_sales_person(name, email):
    c.execute("INSERT INTO sales_people (name, email) VALUES (?, ?)", (name, email))
    conn.commit()

def add_product(name, price):
    c.execute("INSERT INTO products (name, price) VALUES (?, ?)", (name, price))
    conn.commit()

def add_sale(sales_person_id, product_id, quantity):
    c.execute("INSERT INTO sales (sales_person_id, product_id, quantity) VALUES (?, ?, ?)",
              (sales_person_id, product_id, quantity))
    conn.commit()

def open_sales_person_form():
    win = Toplevel(root)
    win.title("Add Sales Person")
    Label(win, text="Name").grid(row=0, column=0)
    name_var = StringVar()
    Entry(win, textvariable=name_var).grid(row=0, column=1)
    Label(win, text="Email").grid(row=1, column=0)
    email_var = StringVar()
    Entry(win, textvariable=email_var).grid(row=1, column=1)
    def submit():
        add_sales_person(name_var.get(), email_var.get())
        win.destroy()
    Button(win, text="Add", command=submit).grid(row=2, column=0, columnspan=2)

def open_product_form():
    win = Toplevel(root)
    win.title("Add Product")
    Label(win, text="Name").grid(row=0, column=0)
    name_var = StringVar()
    Entry(win, textvariable=name_var).grid(row=0, column=1)
    Label(win, text="Price").grid(row=1, column=0)
    price_var = StringVar()
    Entry(win, textvariable=price_var).grid(row=1, column=1)
    def submit():
        add_product(name_var.get(), price_var.get())
        win.destroy()
    Button(win, text="Add", command=submit).grid(row=2, column=0, columnspan=2)

def open_sale_form():
    win = Toplevel(root)
    win.title("Add Sale")
    Label(win, text="Sales Person ID").grid(row=0, column=0)
    sp_id_var = IntVar()
    Entry(win, textvariable=sp_id_var).grid(row=0, column=1)
    Label(win, text="Product ID").grid(row=1, column=0)
    prod_id_var = IntVar()
    Entry(win, textvariable=prod_id_var).grid(row=1, column=1)
    Label(win, text="Quantity").grid(row=2, column=0)
    qty_var = IntVar()
    Entry(win, textvariable=qty_var).grid(row=2, column=1)
    def submit():
        add_sale(sp_id_var.get(), prod_id_var.get(), qty_var.get())
        win.destroy()
    Button(win, text="Add", command=submit).grid(row=3, column=0, columnspan=2)

def open_sales_list():
    win = Toplevel(root)
    win.title("Sales List")
    listbox = Listbox(win, width=80)
    listbox.grid(row=0, column=0)
    c.execute('''
        SELECT sales.id, sales_people.name, products.name, sales.quantity
        FROM sales
        JOIN sales_people ON sales.sales_person_id = sales_people.id
        JOIN products ON sales.product_id = products.id
    ''')
    for row in c.fetchall():
        listbox.insert(END, f"Sale ID: {row[0]}, Sales Person: {row[1]}, Product: {row[2]}, Quantity: {row[3]}")

# Main Menu
root = Tk()
root.title("Sales Database Main Menu")

Button(root, text="Add Sales Person", width=30, command=open_sales_person_form).grid(row=0, column=0, pady=5)
Button(root, text="Add Product", width=30, command=open_product_form).grid(row=1, column=0, pady=5)
Button(root, text="Add Sale", width=30, command=open_sale_form).grid(row=2, column=0, pady=5)
Button(root, text="View Sales List", width=30, command=open_sales_list).grid(row=3, column=0, pady=5)

root.mainloop()
conn.close()