
import tkinter as tk
from tkinter import messagebox
import psycopg2

# ---------------- COLORS : These are variables that store colour codes----------------

BG = "#F3F6FC"
SIDEBAR = "#14213D"
PRIMARY = "#2563EB"
WHITE = "#FFFFFF"
TEXT = "#1E293B"
MUTED = "#64748B"
GREEN = "#16A34A"
ORANGE = "#EA580C"
PURPLE = "#7C3AED"
SUCCESS="#3498DB"
DANGER="#E74C3C"
# ---------------- MAIN WINDOW ----------------

root = tk.Tk()                                        # Creates the main application window.
root.title("Bank Management System")                  # Sets the title displayed in the top bar of the window.
root.geometry("1100x700")                             # Sets the window size.
root.minsize(900, 600)                                # The user cannot make the window smaller than 900 × 600.
root.configure(bg=BG)  


                             

# ---------------- FUNCTIONS ----------------
def connect_database():

    try:
        conn = psycopg2.connect(
            host="localhost",
            database="bank_management_systemgui",
            user="postgres",
            password="@Aksingh#25",
            port="5432"
        )

        cursor = conn.cursor()

        print("Database connected successfully!")

        return conn, cursor

    except Exception as e:
        print("Database connection error:", e)
        return None, None


conn, cursor = connect_database()

if conn is None or cursor is None:
    print("Database connection failed!")


# Function to open Create Account window ********************************

def create_account():

    # Create new window.............

    new_window = tk.Toplevel(root)     # Toplevel() creates a new window.

    new_window.title("Create Account")
    new_window.geometry("500x600")
    new_window.configure(bg="white")

    # Heading............

    heading = tk.Label(
        new_window,
        text="Create New Account",
        font=("Segoe UI", 20, "bold"),
        bg="white",
        fg="#14213D"
    )

    heading.pack(pady=20)


    # Customer ID.............
    
    Customerid_label = tk.Label(
        new_window,
        text="Customer ID",
        font=("Arial", 12),
        bg="white"
    )

    Customerid_label.pack()

    Customerid_entry = tk.Entry(
        new_window,
        font=("Arial", 12),
        width=30
    )

    Customerid_entry.pack(pady=5)

    #  Account number.........................

    Account_no_label = tk.Label(
        new_window,
        text="Account NUmber",
        font=("Arial", 12),
        bg="white"
    )

    Account_no_label.pack()

    Account_no_entry = tk.Entry(
        new_window,
        font=("Arial", 12),
        width=30
    )

    Account_no_entry.pack(pady=5)


#  Customer name..............

    name_label = tk.Label(
        new_window,
        text="Customer name",
        font=("Arial", 12),
        bg="white"
    )

    name_label.pack()

    name_entry = tk.Entry(
        new_window,
        font=("Arial", 12),
        width=30
    )

    name_entry.pack(pady=5)

    # Age...

    age_label = tk.Label(
        new_window,
        text="Age",
        font=("Arial", 12),
        bg="white"
    )

    age_label.pack()

    age_entry = tk.Entry(
        new_window,
        font=("Arial", 12),
        width=30
    )

    age_entry.pack(pady=5)


    # Phone Number............

    phone_label = tk.Label(
        new_window,
        text="Phone Number",
        font=("Arial", 12),
        bg="white"
    )

    phone_label.pack()

    phone_entry = tk.Entry(
        new_window,
        font=("Arial", 12),
        width=30
    )

    phone_entry.pack(pady=5)


    # Address.................

    address_label = tk.Label(
        new_window,
        text="Address",
        font=("Arial", 12),
        bg="white"
    )

    address_label.pack()

    address_entry = tk.Entry(
        new_window,
        font=("Arial", 12),
        width=30
    )

    address_entry.pack(pady=5)


    # Account Type.............

    account_label = tk.Label(
        new_window,
        text="Account Type",
        font=("Arial", 12),
        bg="white"
    )

    account_label.pack()

    account_type_entry = tk.Entry(
        new_window,
        font=("Arial", 12),
        width=30
    )

    account_type_entry.pack(pady=5)


    # Initial Deposit................
    
    deposit_label = tk.Label(
        new_window,
        text="Initial Deposit",
        font=("Arial", 12),
        bg="white"
    )

    deposit_label.pack()

    deposit_entry = tk.Entry(
        new_window,
        font=("Arial", 12),
        width=30
    )

    deposit_entry.pack(pady=5)


    # Submit Function..............

    def submit_details():

        # 1. Collect information from Entry fields
        name = name_entry.get()
        age = age_entry.get()
        phone = phone_entry.get()
        address = address_entry.get()
        account_type = account_type_entry.get()
        deposit = deposit_entry.get()

        # 2. Check empty fields
        if name == "" or age == "" or phone == "" or account_type == "" or deposit == "":
            messagebox.showerror("Error", "Please fill all required fields")
            return

        # 3. Validate age
        if not age.isdigit():
            messagebox.showerror("Error", "Age must contain numbers only")
            return

        # 4. Validate phone
        if not phone.isdigit() or len(phone) != 10:
            messagebox.showerror("Error", "Enter a valid 10-digit phone number")
            return

        # 5. Convert age and deposit into numbers
        age = int(age)

        try:
            deposit = float(deposit)
        except ValueError:
            messagebox.showerror("Error", "Enter a valid deposit amount")
            return

        if deposit < 0:
            messagebox.showerror("Error", "Deposit cannot be negative")
            return

        # 6. Connect to PostgreSQL
        conn = None
        cur = None

        try:

            conn = connect_database()
            cur = conn.cursor()

            # 7. Insert customer information
            cur.execute(
                """
                INSERT INTO customers (name, age, phone, address)
                VALUES (%s, %s, %s, %s)
                RETURNING customer_id
                """,
                (name, age, phone, address)
            )

            customer_id = cur.fetchone()[0]

            # 8. Insert bank account information
            cur.execute(
                """
                INSERT INTO accounts (customer_id, account_type, balance)
                VALUES (%s, %s, %s)
                RETURNING account_number
                """,
                (customer_id, account_type, deposit)
            )

            account_number = cur.fetchone()[0]

            # 9. Save both operations
            conn.commit()

            messagebox.showinfo(
                "Success",
                f"Account created successfully!\n\n"
                f"Customer ID: {customer_id}\n"
                f"Account Number: {account_number}\n"
                f"Name: {name}\n"
                f"Initial Balance: ₹{deposit:.2f}"
            )

        except Exception as e:

            if conn is not None:
                conn.rollback()

            messagebox.showerror("Database Error", str(e))

        finally:

            if cur is not None:
                cur.close()

            if conn is not None:
                conn.close()

    # Submit Button...

    submit_btn = tk.Button(
        new_window,
        text="Submit",
        font=("Arial", 13, "bold"),
        bg="#2563EB",
        fg="white",
        command=submit_details
    )

    submit_btn.pack(pady=20)

# ========= DEPOSITE MONEY ==========

def deposit_money():
    
    deposit_window = tk.Toplevel(root)
    deposit_window.title("Deposit Money")
    deposit_window.geometry("450x350")
    deposit_window.configure(bg="white")

    # Account Number
    tk.Label(
        deposit_window,
        text="Enter Account Number:",
        font=("Arial", 12),
        bg="white"
    ).pack(pady=5)

    account_entry = tk.Entry(
        deposit_window,
        font=("Arial", 12)
    )
    account_entry.pack(pady=5)

    # Deposit Amount
    tk.Label(
        deposit_window,
        text="Enter Deposit Amount:",
        font=("Arial", 12),
        bg="white"
    ).pack(pady=5)

    amount_entry = tk.Entry(
        deposit_window,
        font=("Arial", 12)
    )
    amount_entry.pack(pady=5)

    # Process Deposit
    def submit_deposit():

        if conn is None or cursor is None:
            messagebox.showerror(
                "Database Error",
                "Database is not connected!"
            )
            return

        account_number = account_entry.get()
        amount = amount_entry.get()

        if account_number == "" or amount == "":
            messagebox.showerror("Error", "Please fill all fields")
            return

        if not account_number.isdigit():
            messagebox.showerror("Error", "Invalid account number")
            return

        try:
            amount = float(amount)
        except ValueError:
            messagebox.showerror("Error", "Enter a valid amount")
            return

        if amount <= 0:
            messagebox.showerror(
                "Error",
                "Deposit must be greater than zero"
            )
            return

        try:
            cursor.execute(
                """UPDATE accounts
                   SET balance = balance + %s
                   WHERE account_number = %s
                   RETURNING balance""",
                (amount, int(account_number))
            )

            result = cursor.fetchone()

            if result is None:
                conn.rollback()
                messagebox.showerror("Error", "Account not found")
                return

            # Save the deposit transaction with the balance update.
            cursor.execute(
                """
                INSERT INTO transactions
                (account_number, transaction_type, amount)
                VALUES (%s, %s, %s)
                """,
                (int(account_number), "Deposit", amount)
            )

            conn.commit()

            messagebox.showinfo(
                "Success",
                f"Money deposited successfully!\n"
                f"New Balance: ₹{float(result[0]):.2f}"
            )

        except Exception as e:
                        if conn is not None:
                                conn.rollback()

                        messagebox.showerror("Database Error", str(e))

# Deposit Button
    deposit_button = tk.Button(
        deposit_window,
        text="Deposit",
        font=("Arial", 12, "bold"),
        bg="green",
        fg="white",
        command=submit_deposit
    )

    deposit_button.pack(pady=20)

    

def show_message(name):                               # name is a parameter. It receives information when we call the function.
    messagebox.showinfo(
        "Bank Management System",
        name + " feature will be developed next!"      #This joins two strings together.
    )

def withdraw_money():

    withdraw_window = tk.Toplevel(root)

    withdraw_window.title("Withdraw Money")
    withdraw_window.geometry("400x350")
    withdraw_window.configure(bg="white")

    tk.Label(
        withdraw_window,
        text="Withdraw Money",
        font=("Arial", 20, "bold"),
        bg="white",
        fg="blue"
    ).pack(pady=20)

    tk.Label(
    withdraw_window,
    text="Enter Account Number",
    bg="white"
    ).pack()

    account_entry = tk.Entry(withdraw_window)
    account_entry.pack(pady=10)

    tk.Label(
    withdraw_window,
    text="Enter Withdrawal Amount",
    bg="white"
    ).pack()

    amount_entry = tk.Entry(withdraw_window)
    amount_entry.pack(pady=10)


    
    def submit_withdrawal():

        if conn is None or cursor is None:
            messagebox.showerror(
                "Database Error",
                "Database is not connected!"
            )
            return

        account_number = account_entry.get().strip()
        amount_text = amount_entry.get().strip()

        # Check empty fields
        if account_number == "" or amount_text == "":
            messagebox.showerror("Error", "Please fill all fields")
            return

        # Validate account number
        if not account_number.isdigit():
            messagebox.showerror("Error", "Invalid account number")
            return

        # Validate withdrawal amount
        try:
            amount = float(amount_text)
        except ValueError:
            messagebox.showerror("Error", "Enter a valid amount")
            return

        if amount <= 0:
            messagebox.showerror(
                "Error",
                "Withdrawal amount must be greater than zero"
            )
            return

        try:
            # Check account balance
            cursor.execute(
                """
                SELECT balance
                FROM accounts
                WHERE account_number = %s
                """,
                (int(account_number),)
            )

            result = cursor.fetchone()

            if result is None:
                messagebox.showerror("Error", "Account not found")
                return

            current_balance = float(result[0])

            # Check sufficient balance
            if amount > current_balance:
                messagebox.showerror(
                    "Insufficient Balance",
                    "You do not have enough balance!"
                )
                return

            # Deduct withdrawal amount
            cursor.execute(
                """
                UPDATE accounts
                SET balance = balance - %s
                WHERE account_number = %s
                RETURNING balance
                """,
                (amount, int(account_number))
            )

            result = cursor.fetchone()

            

            # Save withdrawal transaction
            cursor.execute(
                """
                INSERT INTO transactions
                (account_number, transaction_type, amount)
                VALUES (%s, %s, %s)
                """,
                (int(account_number), "Withdrawal", amount)
            )


            conn.commit()

            messagebox.showinfo(
                "Success",
                f"Money withdrawn successfully!\n"
                f"New Balance: ₹{float(result[0]):.2f}"
            )

        except Exception as e:
            conn.rollback()
            messagebox.showerror("Database Error", str(e))

    withdraw_btn = tk.Button(
    withdraw_window,
    text="Withdraw Money",
    font=("Arial", 12, "bold"),
    bg="blue",
    fg="white",
    command=submit_withdrawal
    )

    withdraw_btn.pack(pady=20)
      

def hover_effect(button, normal_color, hover_color):    # This function makes buttons change colour when the mouse moves over them.

    button.bind(                                        # button	Button that we want to style
        "<Enter>",                                      # normal_color	Original button colour
        lambda event: button.config(bg=hover_color)     # hover_color	Colour when mouse enters
    )                                                   # <Enter>	Mouse enters the button
                                                        # <Leave>	Mouse leaves the button
                                                        # config()	Changes widget properties
    button.bind(                                        # lambda	Creates a small anonymous function
        "<Leave>",
        lambda event: button.config(bg=normal_color)
    )


def create_card(parent, title, value, color):

    card = tk.Frame(
        parent,
        bg=WHITE,
        height=125,
        highlightbackground="#E2E8F0",
        highlightthickness=1
    )

    card.pack(side="left", fill="both", expand=True, padx=10)
    card.pack_propagate(False)   # This prevents the Frame from automatically changing its size according to its contents.

#=========creates two labels: one for the title and another for its value.==========

    tk.Label(
        card,
        text=title,
        font=("Segoe UI", 11),
        bg=WHITE,
        fg=MUTED
    ).pack(anchor="w", padx=18, pady=(18, 5))  # padx=10 adds horizontal spacing.

    tk.Label(
        card,
        text=value,
        font=("Segoe UI", 23, "bold"),
        bg=WHITE,
        fg=color
    ).pack(anchor="w", padx=18)


# SIDEBAR == Here we create a Frame inside our main window.
# Fram == A Frame is a container that holds other widgets.
sidebar = tk.Frame(
    root,
    bg=SIDEBAR,
    width=240
)

sidebar.pack(side="left", fill="y")   # fill="y": Fill vertically.
sidebar.pack_propagate(False)

# =============Bank logo / name==============

tk.Label(
    sidebar,
    text="MY BANK",
    font=("Segoe UI", 23, "bold"),
    bg=SIDEBAR,
    fg=WHITE
).pack(pady=(35, 5))

tk.Label(
    sidebar,
    text="MANAGEMENT SYSTEM",
    font=("Segoe UI", 9),
    bg=SIDEBAR,
    fg="#94A3B8"
).pack(pady=(0, 35))


# Navigation buttons  (Instead of writing separate code for six buttons, we write one function and reuse it.)

def create_nav_button(name):

    if name == "Create Account":
        action = create_account

    elif name == "Deposit Money":
        action = deposit_money

    elif name == "Withdraw Money":
        action = withdraw_money

    else:
        action = lambda: show_message(name)

    btn = tk.Button(
        sidebar,
        text="   " + name,
        font=("Segoe UI", 12),
        bg=SIDEBAR,
        fg=WHITE,
        activebackground=PRIMARY,
        activeforeground=WHITE,
        relief="flat",
        bd=0,
        anchor="w",
        padx=15,
        pady=13,
        cursor="hand2",
        command=action
    )

    btn.pack(fill="x", padx=12, pady=4)

    hover_effect(btn, SIDEBAR, "#263B60")

   


create_nav_button("Dashboard")
create_nav_button("Create Account")
create_nav_button("Deposit Money")
create_nav_button("Withdraw Money")
create_nav_button("Check Balance")
create_nav_button("Transfer Money")


# Sidebar bottom text

tk.Label(
    sidebar,
    text="Welcome to My Bank",
    font=("Segoe UI", 10),
    bg=SIDEBAR,
    fg="#94A3B8"
).pack(side="bottom", pady=25)


# ---------------- MAIN CONTENT ----------------

main = tk.Frame(root, bg=BG)
main.pack(side="left", fill="both", expand=True)


# Top heading

top = tk.Frame(main, bg=BG)
top.pack(fill="x", padx=30, pady=25)

tk.Label(
    top,
    text="Bank Dashboard",
    font=("Segoe UI", 25, "bold"),
    bg=BG,
    fg=TEXT
).pack(anchor="w")       # anchor="w" means align the text towards the west (left).

tk.Label(
    top,
    text="Welcome back! Manage your banking activities here.",
    font=("Segoe UI", 11),
    bg=BG,
    fg=MUTED
).pack(anchor="w", pady=5)


# ---------------- DASHBOARD CARDS ----------------

cards_frame = tk.Frame(main, bg=BG)
cards_frame.pack(fill="x", padx=20, pady=15)

create_card(
    cards_frame,
    "Total Customers",
    "0",
    PRIMARY
)

create_card(
    cards_frame,
    "Total Accounts",
    "0",
    PURPLE
)

create_card(
    cards_frame,
    "Total Balance",
    "₹ 0.00",
    GREEN
)


# ---------------- QUICK ACTIONS ----------------

tk.Label(
    main,
    text="Quick Actions",
    font=("Segoe UI", 19, "bold"),
    bg=BG,
    fg=TEXT
).pack(anchor="w", padx=30, pady=(25, 10))


actions_frame = tk.Frame(main, bg=BG)
actions_frame.pack(fill="x", padx=20)
def create_action_button(parent, name, color, action):

    btn = tk.Button(
        parent,
        text=name,
        font=("Segoe UI", 12, "bold"),
        bg=color,
        fg=WHITE,
        activebackground=color,
        activeforeground=WHITE,
        relief="flat",
        bd=0,
        padx=15,
        pady=18,
        cursor="hand2",
        command=action
    )

    btn.pack(side="left", fill="x", expand=True, padx=10)

    hover_effect(btn, color, "#334155")

# Create Account
create_action_button(
    actions_frame,
    "Create Account",
    PRIMARY,
    create_account
)

# Deposit
create_action_button(
    actions_frame,
    "Deposit",
    SUCCESS,
    deposit_money
   )

# Withdraw
create_action_button(
    actions_frame,
    "Withdraw",
    DANGER,
    withdraw_money
)

# ---------------- RECENT TRANSACTIONS ----------------

transaction_frame = tk.Frame(
    main,
    bg=WHITE,
    highlightbackground="#E2E8F0",
    highlightthickness=1
)

transaction_frame.pack(
    fill="both",
    expand=True,
    padx=30,
    pady=30
)

tk.Label(
    transaction_frame,
    text="Recent Transactions",
    font=("Segoe UI", 17, "bold"),
    bg=WHITE,
    fg=TEXT
).pack(anchor="w", padx=20, pady=20)

tk.Label(
    transaction_frame,
    text="No transactions available yet.",
    font=("Segoe UI", 12),
    bg=WHITE,
    fg=MUTED
).pack(pady=40)


# ---------------- RUN APPLICATION ----------------


root.mainloop()
