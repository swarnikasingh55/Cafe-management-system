import sqlite3
import matplotlib
matplotlib.use("TkAgg")  # Important for Tkinter compatibility
import matplotlib.pyplot as plt
from tkinter import messagebox

def show_sales_report():
    try:
        conn = sqlite3.connect("cafe.db")
        cursor = conn.cursor()

        cursor.execute("SELECT item, SUM(total) FROM orders GROUP BY item")
        data = cursor.fetchall()
        conn.close()

        if not data:
            messagebox.showinfo("No Data", "No sales data available.")
            return

        items = [row[0] for row in data]
        totals = [row[1] for row in data]

        plt.figure(figsize=(8, 5))
        bars = plt.bar(items, totals)

        plt.title("Cafe Sales Report", fontsize=14, fontweight="bold")
        plt.xlabel("Items")
        plt.ylabel("Total Sales (₹)")
        plt.xticks(rotation=30)

        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2,
                     height,
                     f"₹{int(height)}",
                     ha='center',
                     va='bottom')

        plt.tight_layout()
        plt.show()

    except Exception as e:
        messagebox.showerror("Report Error", str(e))