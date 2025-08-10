import tkinter as tk
from tkinter import messagebox

# File to store contacts
CONTACTS_FILE = "contacts.txt"

# Save contact to file
def save_contact():
    name = name_entry.get().strip()
    phone = phone_entry.get().strip()
    if name and phone:
        with open(CONTACTS_FILE, "a") as f:
            f.write(f"{name},{phone}\n")
        messagebox.showinfo("Success", "Contact saved!")
        name_entry.delete(0, tk.END)
        phone_entry.delete(0, tk.END)
        load_contacts()
    else:
        messagebox.showwarning("Warning", "Please enter both name and phone.")

# Load and show contacts
def load_contacts():
    contact_list.delete(0, tk.END)
    try:
        with open(CONTACTS_FILE, "r") as f:
            for line in f:
                contact_list.insert(tk.END, line.strip())
    except FileNotFoundError:
        open(CONTACTS_FILE, "w").close()  # Create file if it doesn't exist

# Delete contact
def delete_contact():
    selected = contact_list.curselection()
    if not selected:
        messagebox.showwarning("Warning", "Select a contact to delete.")
        return
    contact_text = contact_list.get(selected[0])
    with open(CONTACTS_FILE, "r") as f:
        lines = f.readlines()
    with open(CONTACTS_FILE, "w") as f:
        for line in lines:
            if line.strip() != contact_text:
                f.write(line)
    load_contacts()
    messagebox.showinfo("Deleted", f"Removed: {contact_text}")

# GUI Setup
window = tk.Tk()
window.title("📇 Contact Book")
window.geometry("400x450")
window.resizable(False, False)

# Labels and entries
tk.Label(window, text="Name:").pack(pady=5)
name_entry = tk.Entry(window, width=40)
name_entry.pack()

tk.Label(window, text="Phone:").pack(pady=5)
phone_entry = tk.Entry(window, width=40)
phone_entry.pack()

tk.Button(window, text="➕ Add Contact", command=save_contact).pack(pady=10)

tk.Label(window, text="Your Contacts:").pack(pady=5)
contact_list = tk.Listbox(window, width=50, height=10)
contact_list.pack()

tk.Button(window, text="❌ Delete Contact", command=delete_contact).pack(pady=10)

# Load contacts on startup
load_contacts()

window.mainloop()