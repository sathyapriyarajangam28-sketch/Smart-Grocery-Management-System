# ---------------- IMPORTS ----------------
import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from PIL import Image, ImageTk
import os

# ---------------- MAIN WINDOW ----------------
root = tk.Tk()
root.title("Smart Grocery Management System")
root.state("zoomed")
root.configure(bg="#f0f4ff")

# Image base path
base_path = os.path.join(os.path.dirname(__file__), "images")

# Global for background
bg_photo = None
bg_label = None
current_bg = None

# Edit image (handle if missing)
try:
    edit_img = ImageTk.PhotoImage(Image.open(os.path.join(base_path, "edit.png")).resize((20, 20)))
except:
    edit_img = None

# ---------- Background Function ----------
def set_background(image_name):
    global bg_photo, bg_label

    image_path = os.path.join(base_path, image_name)

    if not os.path.exists(image_path):
        print("Image Not Found:", image_path)
        return

    # 🔥 Get screen size directly (Better than winfo_width)
    screen_w = root.winfo_screenwidth()
    screen_h = root.winfo_screenheight()

    img = Image.open(image_path)

    # 🔥 Light fit (not heavy zoom)
    img = img.resize((screen_w, screen_h), Image.LANCZOS)

    bg_photo = ImageTk.PhotoImage(img)

    # Remove old background
    if bg_label:
        bg_label.destroy()

    bg_label = tk.Label(root, image=bg_photo)
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)
    bg_label.lower()
# -------------------
TITLE_FONT = ("Arial Black", 32, "bold")          # Titles
BUTTON_FONT = ("Verdana", 16, "bold")             # All buttons
LABEL_FONT = ("Arial", 16, "bold")                # Labels
ENTRY_FONT = ("Arial", 14)                        # Entries & search boxes
TABLE_FONT = ("Arial", 12)                        # Table content
TABLE_HEADING_FONT = ("Arial", 13, "bold")        # Table headings

# Style
style = ttk.Style()
style.theme_use("clam")
style.configure("Treeview.Heading", font=TABLE_HEADING_FONT, background="#34495e", foreground="white", padding=5)
style.configure("Treeview", font=TABLE_FONT, rowheight=30, background="#ecf0f1", foreground="#2c3e50")
style.map("Treeview", background=[('selected', '#3498db')], foreground=[('selected', 'white')])

# ---------------- DATABASE ----------------
conn = sqlite3.connect("grocery.db")
cur = conn.cursor()
cur.execute("""
CREATE TABLE IF NOT EXISTS products(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE,
    unit TEXT,
    discount REAL DEFAULT 0,
    price REAL,
    quantity INTEGER
)
""")
conn.commit()

# ---------------- COMMON FUNCTIONS ----------------
def clear_widgets():
    for widget in root.winfo_children():
        if widget != bg_label:
            widget.destroy()

# =====================================================
# ---------------- LOGIN PAGE ----------------
# =====================================================
def login_page():
    global current_bg
    clear_widgets()
    set_background("login5.jpg")
    
    title = tk.Label(root, text="SMART GROCERY STOCK MONITORING", font=TITLE_FONT,
                     bg="#0B24E3", fg="white")
    title.pack(fill="x", pady=(20, 0))
    
    subtitle = tk.Label(root, text="ADMIN LOGIN", font=("Castellar", 24, "bold"),
                        bg="#e2140a", fg="white")
    subtitle.pack(fill="x", pady=(0, 10))
    
    card = tk.Frame(root, bg="white", bd=8, relief="ridge")
    card.place(relx=0.75, rely=0.5, anchor="center", width=450, height=350)
    
    inner = tk.Frame(card, bg="white", padx=30, pady=30)
    inner.pack(fill="both", expand=True)
    
    tk.Label(inner, text="Username", font=LABEL_FONT, bg="white").pack(anchor="w", pady=(10, 2))
    username = tk.Entry(inner, font=ENTRY_FONT, width=25, bd=2, relief="solid")
    username.pack(pady=5)
    
    tk.Label(inner, text="Password", font=LABEL_FONT, bg="white").pack(anchor="w", pady=(15, 2))
    password = tk.Entry(inner, show="*", font=ENTRY_FONT, width=25, bd=2, relief="solid")
    password.pack(pady=5)
    
    def check_login():
        if username.get() == "admin" and password.get() == "1234":
            dashboard()
        else:
            messagebox.showerror("Error", "Invalid credentials! Use: admin / 1234")
    
    tk.Button(inner, text="LOGIN", font=BUTTON_FONT, bg="#1a0dab", fg="white",
              width=18, command=check_login, relief="raised", bd=3).pack(pady=25)

# =====================================================
# ---------------- DASHBOARD (One by One Vertical) ----------------
# =====================================================
def dashboard():
    global current_bg
    clear_widgets()
    current_bg = "dashboard1.jpg"
    set_background(current_bg)

    # Title
    tk.Label(root,
             text="SMART GROCERY DASHBOARD",
             font=("Segoe UI", 34, "bold"),
             bg="#2c3e50",
             fg="white",
             pady=15).pack(fill="x")

    # Center container
    container = tk.Frame(root, bg="#f0f4ff")
    container.pack(expand=True)

    # Button style
    btn_width = 35
    btn_height = 2

    # Buttons (one by one)
    tk.Button(container,
              text="Add Product",
              font=("Segoe UI", 20, "bold"),
              bg="#27ae60",
              fg="white",
              width=30,
              height=btn_height,
              command=add_product).pack(pady=15)

    tk.Button(container,
              text="View Product",
              font=("Segoe UI", 20, "bold"),
              bg="#2980b9",
              fg="white",
              width=30,
              height=btn_height,
              command=view_product).pack(pady=15)

    tk.Button(container,
              text="Stock Check",
              font=("Segoe UI", 20, "bold"),
              bg="#e67e22",
              fg="white",
              width=30,
              height=btn_height,
              command=stock_check).pack(pady=15)

    tk.Button(container,
              text="Reports",
              font=("Segoe UI", 20, "bold"),
              bg="#8e44ad",
              fg="white",
              width=30,
              height=btn_height,
              command=reports_page).pack(pady=15)

    tk.Button(container,
              text="Logout",
              font=("Segoe UI", 20, "bold"),
              bg="#c0392b",
              fg="white",
              width=30,
              height=btn_height,
              command=login_page).pack(pady=15)
# =====================================================
# ---------------- ADD PRODUCT ----------------
# =====================================================
def add_product():
    global current_bg, add_table
    clear_widgets()
    set_background("add.png")
    
    title = tk.Label(root, text="ADD PRODUCT", font=TITLE_FONT, bg="#2e8b57", fg="white", relief="raised", bd=2)
    title.pack(fill="x", pady=(20, 0))
    
    main_frame = tk.Frame(root, bg="#f0f4ff", relief="ridge", bd=1)
    main_frame.pack(fill="both", expand=True, padx=20, pady=10)
    main_frame.grid_rowconfigure(0, weight=1)
    main_frame.grid_columnconfigure(0, weight=1)
    
    form_frame = tk.Frame(main_frame, bg="#f0f4ff")
    form_frame.grid(row=0, column=0, sticky="nsew", padx=15, pady=15)
    form_frame.grid_columnconfigure(1, weight=1)
    
    temp_products = []
    
    labels = ["Product Name", "Unit", "Discount (%)", "Quantity", "Price"]
    entries = {}
    for i, lbl in enumerate(labels):
        tk.Label(form_frame, text=lbl, font=LABEL_FONT, bg="#f0f4ff").grid(row=i, column=0, sticky="w", pady=6, padx=8)
        if lbl == "Unit":
            combo = ttk.Combobox(form_frame, state="readonly", values=["Kg", "Gram", "mg", "Litre", "mL", "Piece", "Dozen", "Pack", "Box", "Bottle", "Tin", "Can"], width=22, font=ENTRY_FONT)
            combo.grid(row=i, column=1, pady=6, padx=8, sticky="ew")
            entries["unit"] = combo
        else:
            ent = tk.Entry(form_frame, width=28, font=ENTRY_FONT)
            ent.grid(row=i, column=1, pady=6, padx=8, sticky="ew")
            entries[lbl.lower().replace(" (%)", "").replace(" ", "_")] = ent
    
    def add_temp():
        name = entries["product_name"].get().strip()
        unit = entries["unit"].get()
        if not name or not unit:
            messagebox.showerror("Error", "Fill required fields!")
            return
        try:
            discount = float(entries["discount"].get() or 0)
            qty = int(entries["quantity"].get())
            price = float(entries["price"].get())
        except:
            messagebox.showerror("Error", "Invalid numbers!")
            return
        product = (name, unit, discount, price, qty)
        temp_products.append(product)
        add_table.insert("", "end", values=("", name, unit, discount, price, qty))
        for key in entries:
            if key != "unit":
                entries[key].delete(0, tk.END)
            else:
                entries[key].set("")
    
    tk.Button(form_frame, text="Add To Table", bg="#0a8f08", fg="white", width=20,
              command=add_temp, font=BUTTON_FONT, relief="raised", bd=2).grid(row=5, column=0, columnspan=2, pady=15)
    
    table_frame = tk.Frame(main_frame, bg="#f0f4ff")
    table_frame.grid(row=0, column=1, sticky="nsew", padx=15, pady=15)
    
    table_frame.grid_rowconfigure(0, weight=1)
    table_frame.grid_columnconfigure(0, weight=1)
    
    columns = ( "Id","NAME", "UNIT", "DISC", "PRICE", "QTY")
    add_table = ttk.Treeview(table_frame, columns=columns, show="headings")
    # ===== BUTTON FRAME =====
    btn_frame = tk.Frame(main_frame, bg="#f0f4ff")
    btn_frame.grid(row=1, column=0, columnspan=2, pady=20)

    tk.Button(btn_frame,
          text="SAVE ALL",
          font=BUTTON_FONT,
          bg="green",
          fg="white",
          width=15,
          command=save_all_products
          ).grid(row=0, column=0, padx=20)

    tk.Button(btn_frame,
          text="BACK",
          font=BUTTON_FONT,
          bg="red",
          fg="white",
          width=15,
          command=dashboard
          ).grid(row=0, column=1, padx=20)
    scroll = ttk.Scrollbar(table_frame, orient="vertical", command=add_table.yview)
    add_table.configure(yscrollcommand=scroll.set)
    add_table.grid(row=0, column=0, sticky="nsew")
    scroll.grid(row=0, column=1, sticky="ns")
    
    for col in columns:
        add_table.heading(col, text=col)
        add_table.column(col, anchor="center", width=110)
    
    btn_frame = tk.Frame(main_frame, bg="#f0f4ff")
    btn_frame.grid(row=1, column=0, columnspan=2, pady=10, sticky="ew")
def save_all_products():
    rows = add_table.get_children()

    if not rows:
        messagebox.showwarning("Warning", "No products to save!")
        return

    for row in rows:
        data = add_table.item(row)["values"]
        name = data[1]

        # 🔥 Check product already exists
        cur.execute("SELECT id FROM products WHERE name=?", (name,))
        exist = cur.fetchone()

        if exist:
            messagebox.showerror("Error", f"Product '{name}' already exists!")
            continue  # Skip this product

        # ✅ If not exist → Insert
        cur.execute(
            "INSERT INTO products (name, unit, discount, price, quantity) VALUES (?, ?, ?, ?, ?)",
            (data[1], data[2], data[3], data[4], data[5])
        )

    conn.commit()

    messagebox.showinfo("Success", "Products Saved Successfully!")
    add_table.delete(*add_table.get_children())
    # ❌ REMOVE view_product()
# =====================================================
# ---------------- VIEW PRODUCT ----------------
# =====================================================
def view_product():
    global current_bg, view_table, search_entry

    clear_widgets()
    set_background("viewproduct.png")

    title = tk.Label(root, text="PRODUCTS", font=TITLE_FONT,
                     bg="#0d06f2", fg="white", relief="raised", bd=2)
    title.pack(fill="x", pady=(20, 0))

    # SEARCH BAR
    search_frame = tk.Frame(root, bg="#f0f4ff")
    search_frame.pack(pady=10, fill="x", padx=50)

    tk.Label(search_frame, text="Search:", font=LABEL_FONT,
             bg="#f0f4ff").pack(side="left", padx=10)

    search_entry = tk.Entry(search_frame, font=ENTRY_FONT, width=35)
    search_entry.pack(side="left", padx=10)

    search_entry.bind("<KeyRelease>", lambda e: load_view_data(search_entry.get()))

    # TABLE FRAME
    table_frame = tk.Frame(root, bg="#f0f4ff")
    table_frame.pack(fill="both", expand=True, padx=20, pady=25)

# ... Treeview setup etc ...

# 🔹 BACK BUTTON table_frame கீழே
    # 🔥 BACK BUTTON (Bottom Fixed)
    back_frame = tk.Frame(root, bg="#f0f4ff")
    back_frame.pack(fill="x", pady=10)

    tk.Button(back_frame,
          text="BACK",
          font=BUTTON_FONT,
          bg="red",
          fg="white",
          width=15,
          command=dashboard,
          relief="raised",
          bd=2).pack() 

    columns = ("ID", "NAME", "UNIT", "DISC", "PRICE", "QTY", "EDIT", "DELETE")

    view_table = ttk.Treeview(table_frame, columns=columns, show="headings")
    # Row Color Style
    view_table.tag_configure("odd", background="#ffffff")
    view_table.tag_configure("even", background="#eaf2f8")  # light blue effect
    view_table.pack(side="left", fill="both", expand=True)

    scroll = ttk.Scrollbar(table_frame, orient="vertical", command=view_table.yview)
    scroll.pack(side="right", fill="y")

    view_table.configure(yscrollcommand=scroll.set)

    # STYLE (row height + grid feel)
    style = ttk.Style()
    style.configure("Treeview", rowheight=28)

    for col in columns:
        view_table.heading(col, text=col)

        if col in ("EDIT", "DELETE"):
            view_table.column(col, width=90, anchor="center")
        else:
            view_table.column(col, width=120, anchor="center")

    # Row color (light line effect)
    view_table.tag_configure("oddrow", background="#ffffff")
    view_table.tag_configure("evenrow", background="#f2f2f2")

    # Double click action
    view_table.bind("<Double-1>", table_action)

    load_view_data()

def load_view_data(search_term=""):
    for item in view_table.get_children():
        view_table.delete(item)

    query = "SELECT * FROM products"
    params = []

    if search_term:
        query += " WHERE id LIKE ? OR name LIKE ? OR unit LIKE ?"
        params = [f"%{search_term}%"] * 3

    cur.execute(query, params)
    rows = cur.fetchall()

    for i, row in enumerate(rows):
        tag = "evenrow" if i % 2 == 0 else "oddrow"

        view_table.insert(
            "",
            "end",
            values=(row[0], row[1], row[2], row[3], row[4], row[5], "✏ Edit", "🗑 Delete"),
            tags=(tag,)
        )
def table_action(event):
    item = view_table.focus()
    data = view_table.item(item, "values")

    if not data:
        return

    col = view_table.identify_column(event.x)

    # EDIT
    if col == "#7":
        open_update_window(data)

    # DELETE
    elif col == "#8":
        confirm = messagebox.askyesno("Delete", "Delete this product?")
        if confirm:
            cur.execute("DELETE FROM products WHERE id=?", (data[0],))
            conn.commit()
            load_view_data(search_entry.get())

def open_update_window(data):
    update_win = tk.Toplevel(root)
    update_win.title("Update Product")
    update_win.geometry("420x520")
    update_win.configure(bg="#f0f4ff")

    fields = ["Product Name", "Unit", "Discount", "Price", "Quantity"]
    entries = {}

    for i, field in enumerate(fields):
        tk.Label(update_win, text=field, font=LABEL_FONT, bg="#f0f4ff").grid(row=i, column=0, padx=10, pady=8, sticky="w")
        ent = tk.Entry(update_win, font=ENTRY_FONT, width=28)
        ent.grid(row=i, column=1, padx=10, pady=8)

        if len(data) > i+1:
            ent.insert(0, data[i+1])

        entries[field] = ent

    def update_product():
        try:
            cur.execute("""
                UPDATE products 
                SET name=?, unit=?, discount=?, price=?, quantity=? 
                WHERE id=?
            """, (
                entries["Product Name"].get(),
                entries["Unit"].get(),
                float(entries["Discount"].get() or 0),
                float(entries["Price"].get()),
                int(entries["Quantity"].get()),
                data[0]
            ))
            conn.commit()
            messagebox.showinfo("Success", "Product Updated Successfully")
            update_win.destroy()
            load_view_data(search_entry.get())

        except Exception as e:
            messagebox.showerror("Error", str(e))

    tk.Button(update_win, text="UPDATE", bg="blue", fg="white", font=BUTTON_FONT, width=15,
              command=update_product).grid(row=6, column=0, columnspan=2, pady=20)
     
    #===================================================
# ---------------- STOCK CHECK ----------------
# =====================================================
def stock_check():
    global current_bg, stock_table, stock_search
    clear_widgets()
    set_background("stock.png")
    
    title = tk.Label(root, text="STOCK CHECK", font=TITLE_FONT, bg="#8B0000", fg="white", relief="raised", bd=2)
    title.pack(fill="x", pady=(20, 0))
    
    search_frame = tk.Frame(root, bg="#f0f4ff")
    search_frame.pack(pady=10, fill="x", padx=50)
    tk.Label(search_frame, text="Search:", font=LABEL_FONT, bg="#f0f4ff").pack(side="left", padx=10)
    stock_search = tk.Entry(search_frame, font=ENTRY_FONT, width=35)
    stock_search.pack(side="left", padx=10)
    stock_search.bind("<KeyRelease>", filter_stock)
    
    table_frame = tk.Frame(root, bg="#f0f4ff")
    table_frame.pack(fill="both", expand=True, padx=20, pady=5)
    table_frame.grid_rowconfigure(0, weight=1)
    table_frame.grid_columnconfigure(0, weight=1)
    
    columns = ("ID", "NAME", "STOCK", "STATUS")
    stock_table = ttk.Treeview(table_frame, columns=columns, show="headings")
    scroll = ttk.Scrollbar(table_frame, orient="vertical", command=stock_table.yview)
    stock_table.configure(yscrollcommand=scroll.set)
    stock_table.grid(row=0, column=0, sticky="nsew")
    scroll.grid(row=0, column=1, sticky="ns")
    
    for col in columns:
        stock_table.heading(col, text=col)
        stock_table.column(col, anchor="center", width=140)
    
    stock_table.tag_configure("low", background="#C90505")
    stock_table.tag_configure("ok", background="#ccffcc")
    
    filter_stock()
    
    tk.Button(root, text="Back", font=BUTTON_FONT, bg="red", fg="white", command=dashboard, relief="raised", bd=2).pack(pady=10)

def filter_stock(event=None):
    search_text = stock_search.get().strip().lower()
    for item in stock_table.get_children():
        stock_table.delete(item)
    
    cur.execute("SELECT id, name, quantity FROM products")
    rows = cur.fetchall()
    for row in rows:
        pid, name, qty = row
        status = "LOW STOCK" if qty <= 50 else "OK"
        tag = "low" if qty <= 50 else "ok"
        
        if "low" in search_text or search_text == "l":
            if qty <= 50:
                stock_table.insert("", "end", values=(pid, name, qty, status), tags=(tag,))
        elif "ok" in search_text or search_text == "o":
            if qty > 50:
                stock_table.insert("", "end", values=(pid, name, qty, status), tags=(tag,))
        elif search_text in name.lower() or str(qty) in search_text or not search_text:
            stock_table.insert("", "end", values=(pid, name, qty, status), tags=(tag,))

# =====================================================
# ---------------- REPORTS ----------------
# =====================================================
def reports_page():
    global current_bg
    clear_widgets()
    set_background("reports.png")

    # 🔥 TITLE
    title = tk.Label(
        root,
        text="📊 REPORT DASHBOARD",
        font=("Segoe UI", 32, "bold"),
        bg="#1e3c72",
        fg="white",
        pady=15
    )
    title.pack(fill="x")

    # 🔥 CONTENT FRAME
    content = tk.Frame(root, bg="#f4f6f9")
    content.pack(fill="both", expand=True, padx=50, pady=40)

    # ================= CARD STYLE =================
    def create_card(text, color):
        card = tk.Frame(content, bg="white", bd=5, relief="ridge")
        card.pack(fill="x", pady=15)

        label = tk.Label(
            card,
            text=text,
            font=("Segoe UI", 20, "bold"),
            fg=color,
            bg="white",
            pady=20
        )
        label.pack()

    # 🔢 DATABASE VALUES
    cur.execute("SELECT COUNT(*) FROM products")
    total = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM products WHERE quantity <= 50")
    low = cur.fetchone()[0]

    cur.execute("SELECT AVG(price) FROM products")
    avg = cur.fetchone()[0] or 0

    # 🟢 CARDS
    create_card(f"📦 Total Products : {total}", "blue")
    create_card(f"⚠ Low Stock Items : {low}", "red")
    create_card(f"💰 Average Price : ₹{avg:.2f}", "green")

    # 🔥 REPORT BUTTON
    def generate_report():
        report_win = tk.Toplevel(root)
        report_win.title("Full Report")
        report_win.geometry("900x600")
        report_win.configure(bg="#f0f4ff")

        text = tk.Text(report_win, wrap="word", font=("Arial", 13))
        text.pack(fill="both", expand=True, padx=20, pady=20)

        cur.execute("SELECT * FROM products")
        rows = cur.fetchall()

        report_text = "📊 FULL PRODUCT REPORT\n\n"

        for row in rows:
            report_text += (
                f"🆔 ID: {row[0]}\n"
                f"📌 Name: {row[1]}\n"
                f"📦 Unit: {row[2]}\n"
                f"💸 Discount: {row[3]}%\n"
                f"💲 Price: ₹{row[4]}\n"
                f"📊 Quantity: {row[5]}\n"
                "----------------------------\n"
            )

        text.insert("1.0", report_text)
        text.config(state="disabled")

    tk.Button(
        content,
        text="Generate Full Report",
        font=("Segoe UI", 18, "bold"),
        bg="#ff9800",
        fg="white",
        width=25,
        command=generate_report
    ).pack(pady=20)

    tk.Button(
        content,
        text="⬅ Back",
        font=("Segoe UI", 16, "bold"),
        bg="red",
        fg="white",
        width=15,
        command=dashboard
    ).pack(pady=10)
# ---------------- START ----------------
login_page()
root.mainloop()
conn.close()