import tkinter as tk
from tkinter import messagebox
import sqlite3

# ---------------- DATABASE ----------------
conn = sqlite3.connect("flowers.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS flowers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    price REAL,
    email TEXT
)
""")
conn.commit()

# ---------------- FUNCTIONS ----------------
def load_all_flowers():
    flower_list.delete(0, tk.END)
    cursor.execute("SELECT * FROM flowers")
    rows = cursor.fetchall()
    for row in rows:
        flower_list.insert(tk.END, f"{row[0]} | {row[1]} | {row[2]} | {row[3]}")

def add_flower():
    name = name_entry.get()
    price = price_entry.get()
    email = email_entry.get()

    if name == "" or price == "" or email == "":
        messagebox.showerror("Error", "All fields are required")
        return

    cursor.execute("INSERT INTO flowers (name, price, email) VALUES (?, ?, ?)",
                   (name, price, email))
    conn.commit()

    messagebox.showinfo("Success", "🌸 Flower added successfully!")

    name_entry.delete(0, tk.END)
    price_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)

    load_all_flowers()

def search_flower():
    search_list.delete(0, tk.END)
    search = search_entry.get()

    cursor.execute("SELECT * FROM flowers WHERE name LIKE ?", ('%' + search + '%',))
    rows = cursor.fetchall()

    if rows:
        for row in rows:
            search_list.insert(tk.END, f"{row[0]} | {row[1]} | {row[2]} | {row[3]}")
    else:
        messagebox.showwarning("Not Found", "❌ No flower found!")

def delete_selected():
    try:
        selected = flower_list.get(flower_list.curselection())
        flower_id = selected.split("|")[0].strip()
    except:
        messagebox.showerror("Error", "Select a flower to delete")
        return

    cursor.execute("DELETE FROM flowers WHERE id=?", (flower_id,))
    conn.commit()

    messagebox.showinfo("Deleted", "🗑 Flower deleted successfully")
    load_all_flowers()

# ---------------- GUI ----------------
root = tk.Tk()
root.title("🌼 Flower Store")
root.geometry("950x700")
root.configure(bg="#f7f9fc")

# ---------- TITLE ----------
title = tk.Label(root, text="🌸 Flower Store Management System",
                 font=("Segoe UI", 24, "bold"), bg="#f7f9fc", fg="#2c3e50")
title.pack(pady=15)

# -------- ADD FLOWER --------
add_frame = tk.Frame(root, bg="#ffffff", bd=3, relief="groove")
add_frame.pack(pady=10, padx=25, fill="x")

tk.Label(add_frame, text="➕ Add New Flower", font=("Segoe UI", 16, "bold"),
         bg="#ffffff", fg="#34495e").grid(row=0, columnspan=2, pady=10)

tk.Label(add_frame, text="Name", bg="#ffffff", font=("Segoe UI", 12)).grid(row=1, column=0, sticky="w", padx=15)
name_entry = tk.Entry(add_frame, width=35, font=("Segoe UI", 12))
name_entry.grid(row=1, column=1, pady=5)

tk.Label(add_frame, text="Price", bg="#ffffff", font=("Segoe UI", 12)).grid(row=2, column=0, sticky="w", padx=15)
price_entry = tk.Entry(add_frame, width=35, font=("Segoe UI", 12))
price_entry.grid(row=2, column=1, pady=5)

tk.Label(add_frame, text="Email", bg="#ffffff", font=("Segoe UI", 12)).grid(row=3, column=0, sticky="w", padx=15)
email_entry = tk.Entry(add_frame, width=35, font=("Segoe UI", 12))
email_entry.grid(row=3, column=1, pady=5)

tk.Button(add_frame, text="➕ Add Flower", command=add_flower,
          bg="#27ae60", fg="white", font=("Segoe UI", 13, "bold"), width=25).grid(row=4, columnspan=2, pady=15)

# -------- SEARCH FLOWER --------
search_frame = tk.Frame(root, bg="#ffffff", bd=3, relief="groove")
search_frame.pack(pady=10, padx=25, fill="x")

tk.Label(search_frame, text="🔍 Search Flower", font=("Segoe UI", 16, "bold"),
         bg="#ffffff", fg="#34495e").pack(pady=10)

search_entry = tk.Entry(search_frame, width=45, font=("Segoe UI", 12))
search_entry.pack(pady=5)

tk.Button(search_frame, text="Search", command=search_flower,
          bg="#2980b9", fg="white", font=("Segoe UI", 13, "bold"), width=20).pack(pady=10)

# -------- RESULTS --------
result_frame = tk.Frame(root, bg="#f7f9fc")
result_frame.pack(fill="both", expand=True, padx=25, pady=10)

# All Flowers
all_frame = tk.Frame(result_frame, bg="#ffffff", bd=3, relief="groove")
all_frame.pack(side="left", fill="both", expand=True, padx=10)

tk.Label(all_frame, text="📋 All Flowers", font=("Segoe UI", 16, "bold"),
         bg="#ffffff", fg="#34495e").pack(pady=10)

flower_list = tk.Listbox(all_frame, font=("Consolas", 13), selectbackground="#3498db", selectforeground="white")
flower_list.pack(fill="both", expand=True, padx=10, pady=10)

tk.Button(all_frame, text="🗑 Delete Selected", command=delete_selected,
          bg="#c0392b", fg="white", font=("Segoe UI", 12, "bold")).pack(pady=5)

# Search Results
search_frame2 = tk.Frame(result_frame, bg="#ffffff", bd=3, relief="groove")
search_frame2.pack(side="right", fill="both", expand=True, padx=10)

tk.Label(search_frame2, text="🔎 Search Results", font=("Segoe UI", 16, "bold"),
         bg="#ffffff", fg="#34495e").pack(pady=10)

search_list = tk.Listbox(search_frame2, font=("Consolas", 13), selectbackground="#2980b9", selectforeground="white")
search_list.pack(fill="both", expand=True, padx=10, pady=10)

# Load all flowers initially
load_all_flowers()
root.mainloop()
