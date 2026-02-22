import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import database
import billing
import reports

# ---------------- DATABASE CONNECTION ----------------
database.connect()

def query_db(query, values=(), fetch=False):
    conn = sqlite3.connect("cafe.db")
    cursor = conn.cursor()
    cursor.execute(query, values)
    data = cursor.fetchall() if fetch else None
    conn.commit()
    conn.close()
    return data

# ---------------- LOGIN WINDOW ----------------
class Login:
    def __init__(self, root):
        self.root = root
        self.root.title("Cafe Login")
        self.root.geometry("400x300")
        self.root.configure(bg="#2c3e50")
        self.root.resizable(False, False)

        tk.Label(root, text="Cafe Management System",
                 font=("Arial", 18, "bold"),
                 bg="#2c3e50", fg="white").pack(pady=20)

        self.username = tk.Entry(root, font=("Arial", 12))
        self.username.pack(pady=5)
        self.username.insert(0, "Username")

        self.password = tk.Entry(root, show="*", font=("Arial", 12))
        self.password.pack(pady=5)
        self.password.insert(0, "Password")

        tk.Button(root, text="Login",
                  bg="#27ae60", fg="white",
                  font=("Arial", 12, "bold"),
                  command=self.check_login).pack(pady=20)

    def check_login(self):
        user = self.username.get()
        pwd = self.password.get()

        if not user or not pwd:
            messagebox.showerror("Error", "Please enter username & password")
            return

        result = query_db(
            "SELECT * FROM users WHERE username=? AND password=?",
            (user, pwd),
            fetch=True
        )

        if result:
            self.root.destroy()
            open_dashboard()
        else:
            messagebox.showerror("Error", "Invalid Credentials")

# ---------------- DASHBOARD ----------------
def open_dashboard():
    root = tk.Tk()
    root.title("Cafe Dashboard")
    root.geometry("1000x600")
    root.configure(bg="white")

    sidebar = tk.Frame(root, bg="#34495e", width=200)
    sidebar.pack(side="left", fill="y")

    main_area = tk.Frame(root, bg="white")
    main_area.pack(fill="both", expand=True)

    def clear():
        for widget in main_area.winfo_children():
            widget.destroy()

    # --------- MENU ----------
    def menu_screen():
        clear()
        tk.Label(main_area, text="Menu Management",
                 font=("Arial", 18, "bold")).pack(pady=10)

        name = tk.Entry(main_area)
        name.pack(pady=5)
        name.insert(0, "Item Name")

        price = tk.Entry(main_area)
        price.pack(pady=5)
        price.insert(0, "Price")

        def add():
            if not name.get() or not price.get():
                messagebox.showerror("Error", "All fields required")
                return
            try:
                query_db("INSERT INTO menu (name, price) VALUES (?,?)",
                         (name.get(), float(price.get())))
                messagebox.showinfo("Success", "Item Added Successfully")
                name.delete(0, tk.END)
                price.delete(0, tk.END)
            except ValueError:
                messagebox.showerror("Error", "Price must be number")

        tk.Button(main_area, text="Add Item",
                  bg="#2980b9", fg="white",
                  command=add).pack(pady=5)

    # --------- ORDER ----------
    def order_screen():
        clear()
        tk.Label(main_area, text="Take Order",
                 font=("Arial", 18, "bold")).pack(pady=10)

        item = tk.Entry(main_area)
        item.pack(pady=5)
        item.insert(0, "Item Name")

        qty = tk.Entry(main_area)
        qty.pack(pady=5)
        qty.insert(0, "Quantity")

        def place():
            if not item.get() or not qty.get():
                messagebox.showerror("Error", "All fields required")
                return

            try:
                quantity = int(qty.get())
            except ValueError:
                messagebox.showerror("Error", "Quantity must be number")
                return

            menu_item = query_db(
                "SELECT price FROM menu WHERE name=?",
                (item.get(),),
                fetch=True
            )

            if not menu_item:
                messagebox.showerror("Error", "Item not found in menu")
                return

            price = menu_item[0][0]
            total = price * quantity

            query_db(
                "INSERT INTO orders (item, quantity, total) VALUES (?,?,?)",
                (item.get(), quantity, total)
            )

            billing.generate_bill(item.get(), quantity, total)
            messagebox.showinfo("Success", f"Order Placed\nTotal: ₹{total}")

        tk.Button(main_area, text="Place Order",
                  bg="#27ae60", fg="white",
                  command=place).pack(pady=5)

    # --------- REPORT ----------
    def report_screen():
        try:
            reports.show_sales_report()
        except Exception as e:
            messagebox.showerror("Report Error", str(e))

    # Sidebar Buttons
    buttons = [
        ("Menu", menu_screen),
        ("Orders", order_screen),
        ("Reports", report_screen),
        ("Exit", root.quit)
    ]

    for text, cmd in buttons:
        tk.Button(sidebar, text=text, width=20,
                  bg="#2c3e50", fg="white",
                  command=cmd).pack(pady=10)

    root.mainloop()

# ---------------- RUN APP ----------------
if __name__ == "__main__":
    root = tk.Tk()
    Login(root)
    root.mainloop()