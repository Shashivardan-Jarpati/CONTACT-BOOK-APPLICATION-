#!/usr/bin/env python3
"""
Graphical User Interface for Contact Book Application
Modern GUI for managing contacts
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog
from contact_manager import ContactManager


class ContactBookGUI:
    """Graphical user interface for contact management"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Contact Book 📇")
        self.root.geometry("1000x700")
        self.root.configure(bg='#f0f0f0')
        
        self.manager = ContactManager()
        
        # Color scheme
        self.colors = {
            'primary': '#1E88E5',
            'success': '#43A047',
            'danger': '#E53935',
            'warning': '#FB8C00',
            'info': '#00ACC1',
            'bg': '#F5F5F5',
            'card': '#FFFFFF',
            'text': '#212121',
            'secondary_text': '#757575'
        }
        
        # Currently selected contact
        self.selected_contact_id = None
        
        self.setup_ui()
        self.refresh_contact_list()
    
    def setup_ui(self):
        """Set up the user interface"""
        # Header
        self.create_header()
        
        # Main container
        main_container = tk.Frame(self.root, bg=self.colors['bg'])
        main_container.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Left panel - Contact list
        self.create_contact_list_panel(main_container)
        
        # Right panel - Contact details and form
        self.create_details_panel(main_container)
        
        # Bottom panel - Statistics
        self.create_bottom_panel()
    
    def create_header(self):
        """Create header section"""
        header = tk.Frame(self.root, bg=self.colors['primary'], height=70)
        header.pack(fill='x', side='top')
        
        title_label = tk.Label(
            header,
            text="📇 Contact Book",
            font=('Arial', 24, 'bold'),
            bg=self.colors['primary'],
            fg='white',
            pady=15
        )
        title_label.pack()
    
    def create_contact_list_panel(self, parent):
        """Create contact list panel"""
        list_frame = tk.Frame(parent, bg=self.colors['card'], relief='raised', bd=2)
        list_frame.pack(side='left', fill='both', expand=True, padx=(0, 5))
        
        # Header with search
        header_frame = tk.Frame(list_frame, bg=self.colors['card'])
        header_frame.pack(fill='x', padx=10, pady=10)
        
        tk.Label(
            header_frame,
            text="Contacts",
            font=('Arial', 16, 'bold'),
            bg=self.colors['card']
        ).pack(side='left')
        
        # Add button
        add_btn = tk.Button(
            header_frame,
            text="➕ Add",
            command=self.show_add_form,
            bg=self.colors['success'],
            fg='white',
            font=('Arial', 10, 'bold'),
            cursor='hand2',
            relief='flat',
            padx=15,
            pady=5
        )
        add_btn.pack(side='right', padx=5)
        
        # Search bar
        search_frame = tk.Frame(list_frame, bg=self.colors['card'])
        search_frame.pack(fill='x', padx=10, pady=(0, 10))
        
        tk.Label(search_frame, text="🔍 Search:", bg=self.colors['card'], font=('Arial', 10)).pack(side='left', padx=(0, 5))
        
        self.search_var = tk.StringVar()
        self.search_var.trace('w', lambda *args: self.search_contacts())
        search_entry = tk.Entry(search_frame, textvariable=self.search_var, font=('Arial', 11), width=30)
        search_entry.pack(side='left', fill='x', expand=True)
        
        # Filter by category
        filter_frame = tk.Frame(list_frame, bg=self.colors['card'])
        filter_frame.pack(fill='x', padx=10, pady=(0, 10))
        
        tk.Label(filter_frame, text="Category:", bg=self.colors['card'], font=('Arial', 10)).pack(side='left', padx=(0, 5))
        
        self.category_var = tk.StringVar(value="All")
        self.category_combo = ttk.Combobox(
            filter_frame,
            textvariable=self.category_var,
            state='readonly',
            width=20,
            font=('Arial', 10)
        )
        self.category_combo.pack(side='left')
        self.category_combo.bind('<<ComboboxSelected>>', lambda e: self.refresh_contact_list())
        self.update_category_filter()
        
        # Contact listbox with scrollbar
        list_container = tk.Frame(list_frame, bg=self.colors['card'])
        list_container.pack(fill='both', expand=True, padx=10, pady=(0, 10))
        
        scrollbar = tk.Scrollbar(list_container)
        scrollbar.pack(side='right', fill='y')
        
        self.contact_listbox = tk.Listbox(
            list_container,
            yscrollcommand=scrollbar.set,
            font=('Arial', 11),
            selectmode='single',
            bg=self.colors['bg'],
            relief='flat',
            highlightthickness=0
        )
        self.contact_listbox.pack(side='left', fill='both', expand=True)
        scrollbar.config(command=self.contact_listbox.yview)
        
        self.contact_listbox.bind('<<ListboxSelect>>', self.on_contact_select)
        
        # Action buttons
        btn_frame = tk.Frame(list_frame, bg=self.colors['card'])
        btn_frame.pack(fill='x', padx=10, pady=(0, 10))
        
        buttons = [
            ("📋 View", self.view_contact, self.colors['info']),
            ("✎ Edit", self.edit_contact, self.colors['warning']),
            ("🗑️ Delete", self.delete_contact, self.colors['danger']),
        ]
        
        for text, command, color in buttons:
            btn = tk.Button(
                btn_frame,
                text=text,
                command=command,
                bg=color,
                fg='white',
                font=('Arial', 10, 'bold'),
                cursor='hand2',
                relief='flat',
                padx=10,
                pady=5
            )
            btn.pack(side='left', expand=True, fill='x', padx=2)
    
    def create_details_panel(self, parent):
        """Create contact details panel"""
        details_frame = tk.Frame(parent, bg=self.colors['card'], relief='raised', bd=2)
        details_frame.pack(side='left', fill='both', expand=True, padx=(5, 0))
        
        # Title
        self.details_title = tk.Label(
            details_frame,
            text="Contact Details",
            font=('Arial', 16, 'bold'),
            bg=self.colors['card'],
            fg=self.colors['text']
        )
        self.details_title.pack(pady=15)
        
        # Scrollable frame for details
        canvas = tk.Canvas(details_frame, bg=self.colors['card'], highlightthickness=0)
        scrollbar = ttk.Scrollbar(details_frame, orient="vertical", command=canvas.yview)
        self.scrollable_frame = tk.Frame(canvas, bg=self.colors['card'])
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True, padx=10)
        scrollbar.pack(side="right", fill="y")
        
        # Create form fields
        self.create_form_fields()
        
        # Initially show welcome message
        self.show_welcome_message()
    
    def create_form_fields(self):
        """Create input form fields"""
        form_frame = tk.Frame(self.scrollable_frame, bg=self.colors['card'])
        form_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Name
        tk.Label(form_frame, text="Name *", bg=self.colors['card'], font=('Arial', 11, 'bold')).pack(anchor='w', pady=(10, 0))
        self.name_entry = tk.Entry(form_frame, font=('Arial', 11), width=40)
        self.name_entry.pack(fill='x', pady=(5, 0))
        
        # Phone
        tk.Label(form_frame, text="Phone Number *", bg=self.colors['card'], font=('Arial', 11, 'bold')).pack(anchor='w', pady=(10, 0))
        self.phone_entry = tk.Entry(form_frame, font=('Arial', 11), width=40)
        self.phone_entry.pack(fill='x', pady=(5, 0))
        
        # Email
        tk.Label(form_frame, text="Email", bg=self.colors['card'], font=('Arial', 11, 'bold')).pack(anchor='w', pady=(10, 0))
        self.email_entry = tk.Entry(form_frame, font=('Arial', 11), width=40)
        self.email_entry.pack(fill='x', pady=(5, 0))
        
        # Address
        tk.Label(form_frame, text="Address", bg=self.colors['card'], font=('Arial', 11, 'bold')).pack(anchor='w', pady=(10, 0))
        self.address_text = tk.Text(form_frame, font=('Arial', 11), height=3, width=40)
        self.address_text.pack(fill='x', pady=(5, 0))
        
        # Category
        tk.Label(form_frame, text="Category", bg=self.colors['card'], font=('Arial', 11, 'bold')).pack(anchor='w', pady=(10, 0))
        self.category_entry = tk.Entry(form_frame, font=('Arial', 11), width=40)
        self.category_entry.insert(0, "General")
        self.category_entry.pack(fill='x', pady=(5, 0))
        
        # Notes
        tk.Label(form_frame, text="Notes", bg=self.colors['card'], font=('Arial', 11, 'bold')).pack(anchor='w', pady=(10, 0))
        self.notes_text = tk.Text(form_frame, font=('Arial', 10), height=4, width=40)
        self.notes_text.pack(fill='x', pady=(5, 0))
        
        # Button frame
        self.button_frame = tk.Frame(form_frame, bg=self.colors['card'])
        self.button_frame.pack(fill='x', pady=20)
        
        # Will be populated based on mode (add/edit/view)
    
    def create_bottom_panel(self):
        """Create bottom statistics panel"""
        bottom_frame = tk.Frame(self.root, bg=self.colors['primary'], height=40)
        bottom_frame.pack(fill='x', side='bottom')
        
        # Left side - statistics
        self.stats_label = tk.Label(
            bottom_frame,
            text="",
            font=('Arial', 10),
            bg=self.colors['primary'],
            fg='white',
            anchor='w',
            padx=20
        )
        self.stats_label.pack(side='left', fill='x', expand=True)
        
        # Right side - export/import buttons
        btn_frame = tk.Frame(bottom_frame, bg=self.colors['primary'])
        btn_frame.pack(side='right', padx=10)
        
        export_btn = tk.Button(
            btn_frame,
            text="📤 Export CSV",
            command=self.export_contacts,
            bg=self.colors['card'],
            fg=self.colors['primary'],
            font=('Arial', 9, 'bold'),
            cursor='hand2',
            relief='flat',
            padx=10,
            pady=5
        )
        export_btn.pack(side='left', padx=2)
        
        import_btn = tk.Button(
            btn_frame,
            text="📥 Import CSV",
            command=self.import_contacts,
            bg=self.colors['card'],
            fg=self.colors['primary'],
            font=('Arial', 9, 'bold'),
            cursor='hand2',
            relief='flat',
            padx=10,
            pady=5
        )
        import_btn.pack(side='left', padx=2)
        
        self.update_statistics()
    
    def show_welcome_message(self):
        """Show welcome message when no contact is selected"""
        self.clear_form()
        self.details_title.config(text="Welcome to Contact Book")
        
        welcome_label = tk.Label(
            self.scrollable_frame,
            text="👈 Select a contact from the list\nor click '➕ Add' to create a new contact",
            font=('Arial', 14),
            bg=self.colors['card'],
            fg=self.colors['secondary_text'],
            justify='center'
        )
        welcome_label.pack(expand=True, pady=100)
    
    def show_add_form(self):
        """Show form for adding new contact"""
        self.selected_contact_id = None
        self.clear_form()
        self.details_title.config(text="Add New Contact")
        
        # Clear previous buttons
        for widget in self.button_frame.winfo_children():
            widget.destroy()
        
        # Add buttons
        save_btn = tk.Button(
            self.button_frame,
            text="💾 Save Contact",
            command=self.save_contact,
            bg=self.colors['success'],
            fg='white',
            font=('Arial', 12, 'bold'),
            cursor='hand2',
            relief='flat',
            padx=30,
            pady=10
        )
        save_btn.pack(side='left', expand=True, fill='x', padx=(0, 5))
        
        cancel_btn = tk.Button(
            self.button_frame,
            text="✖ Cancel",
            command=self.show_welcome_message,
            bg=self.colors['secondary_text'],
            fg='white',
            font=('Arial', 12, 'bold'),
            cursor='hand2',
            relief='flat',
            padx=30,
            pady=10
        )
        cancel_btn.pack(side='left', expand=True, fill='x', padx=(5, 0))
    
    def save_contact(self):
        """Save new or updated contact"""
        name = self.name_entry.get().strip()
        phone = self.phone_entry.get().strip()
        email = self.email_entry.get().strip()
        address = self.address_text.get('1.0', 'end-1c').strip()
        category = self.category_entry.get().strip() or "General"
        notes = self.notes_text.get('1.0', 'end-1c').strip()
        
        # Validate
        if not name:
            messagebox.showerror("Error", "Name is required!")
            return
        
        if not phone:
            messagebox.showerror("Error", "Phone number is required!")
            return
        
        if not self.manager.validate_phone(phone):
            if not messagebox.askyesno("Warning", "Phone number format may be invalid. Continue anyway?"):
                return
        
        if email and not self.manager.validate_email(email):
            if not messagebox.askyesno("Warning", "Email format may be invalid. Continue anyway?"):
                return
        
        try:
            if self.selected_contact_id:
                # Update existing contact
                self.manager.update_contact(
                    self.selected_contact_id,
                    name=name,
                    phone=phone,
                    email=email,
                    address=address,
                    category=category,
                    notes=notes
                )
                messagebox.showinfo("Success", "Contact updated successfully!")
            else:
                # Add new contact
                contact = self.manager.add_contact(name, phone, email, address, notes, category)
                self.selected_contact_id = contact.id
                messagebox.showinfo("Success", "Contact added successfully!")
            
            self.refresh_contact_list()
            self.view_contact()
            self.update_statistics()
            self.update_category_filter()
            
        except ValueError as e:
            messagebox.showerror("Error", str(e))
    
    def view_contact(self):
        """View selected contact details"""
        if not self.selected_contact_id:
            messagebox.showwarning("Warning", "Please select a contact first!")
            return
        
        contact = self.manager.get_contact(self.selected_contact_id)
        if not contact:
            messagebox.showerror("Error", "Contact not found!")
            return
        
        self.clear_form()
        self.details_title.config(text=f"Contact: {contact.name}")
        
        # Populate form with contact data
        self.name_entry.insert(0, contact.name)
        self.name_entry.config(state='readonly')
        
        self.phone_entry.insert(0, contact.phone)
        self.phone_entry.config(state='readonly')
        
        self.email_entry.insert(0, contact.email)
        self.email_entry.config(state='readonly')
        
        self.address_text.insert('1.0', contact.address)
        self.address_text.config(state='disabled')
        
        self.category_entry.insert(0, contact.category)
        self.category_entry.config(state='readonly')
        
        self.notes_text.insert('1.0', contact.notes)
        self.notes_text.config(state='disabled')
        
        # Clear previous buttons
        for widget in self.button_frame.winfo_children():
            widget.destroy()
        
        # Add view mode buttons
        edit_btn = tk.Button(
            self.button_frame,
            text="✎ Edit",
            command=self.edit_contact,
            bg=self.colors['warning'],
            fg='white',
            font=('Arial', 11, 'bold'),
            cursor='hand2',
            relief='flat',
            padx=20,
            pady=8
        )
        edit_btn.pack(side='left', expand=True, fill='x', padx=(0, 5))
        
        delete_btn = tk.Button(
            self.button_frame,
            text="🗑️ Delete",
            command=self.delete_contact,
            bg=self.colors['danger'],
            fg='white',
            font=('Arial', 11, 'bold'),
            cursor='hand2',
            relief='flat',
            padx=20,
            pady=8
        )
        delete_btn.pack(side='left', expand=True, fill='x', padx=5)
        
        # Show metadata
        meta_frame = tk.Frame(self.scrollable_frame, bg=self.colors['bg'], relief='groove', bd=1)
        meta_frame.pack(fill='x', padx=20, pady=20)
        
        tk.Label(
            meta_frame,
            text=f"Created: {contact.created_at} | Updated: {contact.updated_at}",
            font=('Arial', 9),
            bg=self.colors['bg'],
            fg=self.colors['secondary_text']
        ).pack(pady=10)
    
    def edit_contact(self):
        """Edit selected contact"""
        if not self.selected_contact_id:
            messagebox.showwarning("Warning", "Please select a contact first!")
            return
        
        contact = self.manager.get_contact(self.selected_contact_id)
        if not contact:
            messagebox.showerror("Error", "Contact not found!")
            return
        
        self.clear_form()
        self.details_title.config(text=f"Edit Contact: {contact.name}")
        
        # Populate form
        self.name_entry.insert(0, contact.name)
        self.phone_entry.insert(0, contact.phone)
        self.email_entry.insert(0, contact.email)
        self.address_text.insert('1.0', contact.address)
        self.category_entry.delete(0, 'end')
        self.category_entry.insert(0, contact.category)
        self.notes_text.insert('1.0', contact.notes)
        
        # Clear previous buttons
        for widget in self.button_frame.winfo_children():
            widget.destroy()
        
        # Add edit mode buttons
        save_btn = tk.Button(
            self.button_frame,
            text="💾 Save Changes",
            command=self.save_contact,
            bg=self.colors['success'],
            fg='white',
            font=('Arial', 12, 'bold'),
            cursor='hand2',
            relief='flat',
            padx=30,
            pady=10
        )
        save_btn.pack(side='left', expand=True, fill='x', padx=(0, 5))
        
        cancel_btn = tk.Button(
            self.button_frame,
            text="✖ Cancel",
            command=self.view_contact,
            bg=self.colors['secondary_text'],
            fg='white',
            font=('Arial', 12, 'bold'),
            cursor='hand2',
            relief='flat',
            padx=30,
            pady=10
        )
        cancel_btn.pack(side='left', expand=True, fill='x', padx=(5, 0))
    
    def delete_contact(self):
        """Delete selected contact"""
        if not self.selected_contact_id:
            messagebox.showwarning("Warning", "Please select a contact first!")
            return
        
        contact = self.manager.get_contact(self.selected_contact_id)
        if not contact:
            messagebox.showerror("Error", "Contact not found!")
            return
        
        if messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete '{contact.name}'?"):
            if self.manager.delete_contact(self.selected_contact_id):
                messagebox.showinfo("Success", "Contact deleted successfully!")
                self.selected_contact_id = None
                self.refresh_contact_list()
                self.show_welcome_message()
                self.update_statistics()
                self.update_category_filter()
            else:
                messagebox.showerror("Error", "Failed to delete contact!")
    
    def refresh_contact_list(self):
        """Refresh the contact list display"""
        self.contact_listbox.delete(0, tk.END)
        
        # Get filtered contacts
        category = self.category_var.get()
        if category == "All":
            contacts = self.manager.get_all_contacts()
        else:
            contacts = self.manager.get_contacts_by_category(category)
        
        # Populate list
        for contact in contacts:
            display_text = f"{contact.name:30s} | {contact.phone:20s}"
            self.contact_listbox.insert(tk.END, display_text)
            # Store contact ID as hidden data
            self.contact_listbox.itemconfig(tk.END, {'bg': self.colors['bg']})
    
    def search_contacts(self):
        """Search contacts and update list"""
        query = self.search_var.get().strip()
        
        self.contact_listbox.delete(0, tk.END)
        
        if query:
            contacts = self.manager.search_contacts(query)
        else:
            category = self.category_var.get()
            if category == "All":
                contacts = self.manager.get_all_contacts()
            else:
                contacts = self.manager.get_contacts_by_category(category)
        
        for contact in contacts:
            display_text = f"{contact.name:30s} | {contact.phone:20s}"
            self.contact_listbox.insert(tk.END, display_text)
    
    def on_contact_select(self, event):
        """Handle contact selection from list"""
        selection = self.contact_listbox.curselection()
        if not selection:
            return
        
        index = selection[0]
        
        # Get all contacts that match current filter
        category = self.category_var.get()
        query = self.search_var.get().strip()
        
        if query:
            contacts = self.manager.search_contacts(query)
        elif category == "All":
            contacts = self.manager.get_all_contacts()
        else:
            contacts = self.manager.get_contacts_by_category(category)
        
        if 0 <= index < len(contacts):
            self.selected_contact_id = contacts[index].id
            self.view_contact()
    
    def clear_form(self):
        """Clear all form fields"""
        # Clear all widgets in scrollable frame
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        
        # Recreate form
        self.create_form_fields()
    
    def update_statistics(self):
        """Update statistics display"""
        stats = self.manager.get_statistics()
        stats_text = f"Total Contacts: {stats['total']} | With Email: {stats['with_email']} | With Address: {stats['with_address']}"
        self.stats_label.config(text=stats_text)
    
    def update_category_filter(self):
        """Update category filter dropdown"""
        categories = ["All"] + self.manager.get_categories()
        self.category_combo['values'] = categories
    
    def export_contacts(self):
        """Export contacts to CSV"""
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        
        if filename:
            if self.manager.export_to_csv(filename):
                messagebox.showinfo("Success", f"Contacts exported to {filename}")
            else:
                messagebox.showerror("Error", "Failed to export contacts!")
    
    def import_contacts(self):
        """Import contacts from CSV"""
        filename = filedialog.askopenfilename(
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        
        if filename:
            count = self.manager.import_from_csv(filename)
            if count > 0:
                messagebox.showinfo("Success", f"Successfully imported {count} contact(s)!")
                self.refresh_contact_list()
                self.update_statistics()
                self.update_category_filter()
            else:
                messagebox.showwarning("Warning", "No contacts imported. Check file format.")


def main():
    """Entry point for GUI application"""
    root = tk.Tk()
    app = ContactBookGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
