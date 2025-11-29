import tkinter as tk
from tkinter import messagebox
import json
import os

# ------------------------------
# Contact Class (OOP)
# ------------------------------
class Contact:
    def __init__(self, name, phone, email, address):
        self.name = name
        self.phone = phone
        self.email = email
        self.address = address

    def to_dict(self):
        """Return contact data as dictionary for saving."""
        return {
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "address": self.address
        }

# ------------------------------
# Address Book Logic
# ------------------------------
class AddressBook:
    def __init__(self, file_path="contacts.json"):
        self.file_path = file_path
        self.contacts = []

        # Load existing contacts if file exists
        if os.path.exists(self.file_path):
            self.load_contacts()

    def add_contact(self, contact):
        self.contacts.append(contact)

    def edit_contact(self, index, new_contact):
        self.contacts[index] = new_contact

    def delete_contact(self, index):
        del self.contacts[index]

    def search_contacts(self, query):
        query = query.lower()
        return [
            c for c in self.contacts
            if query in c.name.lower() or
               query in c.phone.lower() or
               query in c.email.lower()
        ]

    def save_contacts(self):
        data = [c.to_dict() for c in self.contacts]
        with open(self.file_path, "w") as f:
            json.dump(data, f, indent=4)

    def load_contacts(self):
        with open(self.file_path, "r") as f:
            data = json.load(f)
            for c in data:
                self.contacts.append(
                    Contact(c["name"], c["phone"], c["email"], c["address"])
                )

# ------------------------------
# Tkinter GUI
# ------------------------------
class AddressBookGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Address Book")

        self.book = AddressBook()

        # Input fields
        tk.Label(root, text="Name").grid(row=0, column=0)
        tk.Label(root, text="Phone").grid(row=1, column=0)
        tk.Label(root, text="Email").grid(row=2, column=0)
        tk.Label(root, text="Address").grid(row=3, column=0)

        self.entry_name = tk.Entry(root)
        self.entry_phone = tk.Entry(root)
        self.entry_email = tk.Entry(root)
        self.entry_address = tk.Entry(root)

        self.entry_name.grid(row=0, column=1)
        self.entry_phone.grid(row=1, column=1)
        self.entry_email.grid(row=2, column=1)
        self.entry_address.grid(row=3, column=1)

        # Buttons
        tk.Button(root, text="Add Contact", command=self.add_contact).grid(row=4, column=0)
        tk.Button(root, text="Edit Contact", command=self.edit_contact).grid(row=4, column=1)
        tk.Button(root, text="Delete Contact", command=self.delete_contact).grid(row=5, column=0)
        tk.Button(root, text="Search Contact", command=self.search_contact).grid(row=5, column=1)
        tk.Button(root, text="Save Contacts", command=self.save_contacts).grid(row=6, column=0)
        tk.Button(root, text="Load Contacts", command=self.load_contacts).grid(row=6, column=1)

        # Listbox
        self.listbox = tk.Listbox(root, width=50)
        self.listbox.grid(row=7, columnspan=2)

        self.refresh_listbox()

    # ------------------------------
    # GUI Logic
    # ------------------------------
    def get_contact_data(self):
        name = self.entry_name.get()
        phone = self.entry_phone.get()
        email = self.entry_email.get()
        address = self.entry_address.get()

        if not name or not phone:
            raise ValueError("Name and Phone cannot be empty!")

        return Contact(name, phone, email, address)

    def add_contact(self):
        try:
            contact = self.get_contact_data()
            self.book.add_contact(contact)
            self.refresh_listbox()
            messagebox.showinfo("Success", "Contact added!")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def edit_contact(self):
        try:
            index = self.listbox.curselection()[0]
            new_contact = self.get_contact_data()
            self.book.edit_contact(index, new_contact)
            self.refresh_listbox()
            messagebox.showinfo("Success", "Contact edited!")
        except IndexError:
            messagebox.showerror("Error", "No contact selected!")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def delete_contact(self):
        try:
            index = self.listbox.curselection()[0]
            self.book.delete_contact(index)
            self.refresh_listbox()
            messagebox.showinfo("Success", "Contact deleted!")
        except IndexError:
            messagebox.showerror("Error", "No contact selected!")

    def search_contact(self):
        query = self.entry_name.get()
        results = self.book.search_contacts(query)

        self.listbox.delete(0, tk.END)
        for c in results:
            self.listbox.insert(tk.END, f"{c.name} | {c.phone} | {c.email}")

    def save_contacts(self):
        self.book.save_contacts()
        messagebox.showinfo("Success", "Contacts saved!")

    def load_contacts(self):
        self.book.load_contacts()
        self.refresh_listbox()
        messagebox.showinfo("Success", "Contacts loaded!")

    def refresh_listbox(self):
        self.listbox.delete(0, tk.END)
        for c in self.book.contacts:
            self.listbox.insert(tk.END, f"{c.name} | {c.phone} | {c.email}")

# ------------------------------
# Main Function
# ------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    gui = AddressBookGUI(root)
    root.mainloop()
