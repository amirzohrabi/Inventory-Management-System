import tkinter as tk
from tkinter import messagebox
import jdatetime
import database

def validate_exp_date(date_str):
    try:
        y, m, d = map(int, date_str.split("-"))
        jdatetime.date(y, m, d)
        return True
    except:
        return False

def update_time():
    now = jdatetime.datetime.now()
    time_label.config(text=now.strftime("%Y-%m-%d %H:%M:%S"))
    root.after(1000, update_time)

def add_product():
    try:
        exp_date = exp_entry.get()
        if not validate_exp_date(exp_date):
            messagebox.showerror("خطا", "تاریخ انقضا نامعتبر است! فرمت صحیح: YYYY-MM-DD")
            return
        product = {
            "name": name_entry.get(),
            "price": float(price_entry.get()),
            "quantity": int(quantity_entry.get()),
            "exp": exp_date
        }
        database.add_product(product)
        messagebox.showinfo("موفق", "محصول اضافه شد")
        clear()
        show_all()
    except Exception as e:
        messagebox.showerror("خطا", f"{e}")

def edit_product():
    try:
        exp_date = exp_entry.get()
        if not validate_exp_date(exp_date):
            messagebox.showerror("خطا", "تاریخ انقضا نامعتبر است! فرمت صحیح: YYYY-MM-DD")
            return
        new_data = {
            "price": float(price_entry.get()),
            "quantity": int(quantity_entry.get()),
            "exp": exp_date
        }
        if database.edit_product(name_entry.get(), new_data):
            messagebox.showinfo("موفق", "محصول ویرایش شد")
            clear()
            show_all()
        else:
            messagebox.showerror("خطا", "محصول پیدا نشد")
    except Exception as e:
        messagebox.showerror("خطا", f"{e}")

def delete_product():
    if database.delete_product(name_entry.get()):
        messagebox.showinfo("موفق", "محصول حذف شد")
        clear()
        show_all()
    else:
        messagebox.showerror("خطا", "محصول پیدا نشد")

def show_products(products):
    product_listbox.delete(0, tk.END)
    for p in products:
        product_listbox.insert(
            tk.END,
            f"نام: {p[0]} | قیمت: {p[1]} | موجودی: {p[2]} | انقضا(شمسی): {p[3]}"
        )

def show_all():
    show_products(database.get_all_products())

def count_products_cmd():
    messagebox.showinfo("تعداد", f"تعداد کل محصولات: {database.count_products()}")

def low_stock():
    show_products(database.low_stock_products())

def near_exp():
    show_products(database.near_exp_products())

def clear():
    name_entry.delete(0, tk.END)
    price_entry.delete(0, tk.END)
    quantity_entry.delete(0, tk.END)
    exp_entry.delete(0, tk.END)

def on_listbox_select(event):
    try:
        index = product_listbox.curselection()[0]
        all_products = database.get_all_products()
        selected = all_products[index]
        name_entry.delete(0, tk.END)
        name_entry.insert(0, selected[0])
        price_entry.delete(0, tk.END)
        price_entry.insert(0, selected[1])
        quantity_entry.delete(0, tk.END)
        quantity_entry.insert(0, selected[2])
        exp_entry.delete(0, tk.END)
        exp_entry.insert(0, selected[3])
    except IndexError:
        pass

root = tk.Tk()
root.title("مدیریت فروشگاه")
root.geometry("780x800")
root.configure(bg="#E3F2FD")

PRIMARY_COLOR = "#1976D2"

time_label = tk.Label(root, fg=PRIMARY_COLOR, bg="#E3F2FD", font=("Arial", 12, "bold"))
time_label.grid(row=0, column=0, columnspan=4, pady=10)

labels = ["نام محصول", "قیمت", "موجودی", "تاریخ انقضا (شمسی YYYY-MM-DD)"]
for i, lbl in enumerate(labels, start=1):
    tk.Label(root, text=lbl, bg="#E3F2FD", fg=PRIMARY_COLOR, font=("Arial", 11, "bold")).grid(row=i, column=0, sticky="w", padx=10, pady=5)

name_entry = tk.Entry(root, font=("Arial", 11), bd=2, relief="groove")
price_entry = tk.Entry(root, font=("Arial", 11), bd=2, relief="groove")
quantity_entry = tk.Entry(root, font=("Arial", 11), bd=2, relief="groove")
exp_entry = tk.Entry(root, font=("Arial", 11), bd=2, relief="groove")

entries = [name_entry, price_entry, quantity_entry, exp_entry]
for i, entry in enumerate(entries, start=1):
    entry.grid(row=i, column=1, padx=10, pady=5, sticky="ew")

product_listbox = tk.Listbox(root, width=90, height=15, bg="#BBDEFB", fg="#0D47A1", font=("Arial", 11))
product_listbox.grid(row=6, column=0, columnspan=4, pady=10, padx=10)
product_listbox.bind("<<ListboxSelect>>", on_listbox_select)

buttons = [
    ("افزودن محصول", add_product),
    ("ویرایش محصول", edit_product),
    ("حذف محصول", delete_product),
    ("نمایش همه محصولات", show_all),
    ("تعداد کل محصولات", count_products_cmd),
    ("محصولات موجودی<5", low_stock),
    ("محصولات نزدیک انقضا", near_exp)
]

for i, (text_btn, cmd) in enumerate(buttons, start=7):
    tk.Button(root, text=text_btn, command=cmd, width=35,
              bg=PRIMARY_COLOR, fg="white", font=("Arial", 11, "bold"),
              activebackground="#1565C0", activeforeground="white").grid(row=i, column=0, columnspan=4, pady=5, padx=10)

update_time()
root.mainloop()
