#!/usr/bin/env python3
"""
Command Line Interface for Contact Book Application
Interactive menu-driven contact management tool
"""

import sys
from contact_manager import ContactManager


class ContactBookCLI:
    """Command-line interface for contact management"""
    
    def __init__(self):
        self.manager = ContactManager()
        self.running = True
    
    def display_banner(self):
        """Display application banner"""
        print("\n" + "="*60)
        print("             📇 CONTACT BOOK APPLICATION")
        print("          Manage Your Contacts Efficiently")
        print("="*60)
    
    def display_menu(self):
        """Display main menu"""
        print("\n" + "-"*60)
        print("MAIN MENU:")
        print("-"*60)
        print("1.  Add New Contact")
        print("2.  View All Contacts")
        print("3.  Search Contacts")
        print("4.  View Contact Details")
        print("5.  Update Contact")
        print("6.  Delete Contact")
        print("7.  View by Category")
        print("8.  Export to CSV")
        print("9.  Import from CSV")
        print("10. View Statistics")
        print("0.  Exit")
        print("-"*60)
    
    def add_contact(self):
        """Add a new contact"""
        print("\n--- Add New Contact ---")
        
        # Get name
        name = input("Enter name (required): ").strip()
        if not name:
            print("❌ Name cannot be empty!")
            return
        
        # Get phone
        phone = input("Enter phone number (required): ").strip()
        if not phone:
            print("❌ Phone number cannot be empty!")
            return
        
        if not self.manager.validate_phone(phone):
            print("⚠️  Warning: Phone number format may be invalid")
            confirm = input("Continue anyway? (y/n): ").lower()
            if confirm != 'y':
                return
        
        # Get email
        email = input("Enter email (optional): ").strip()
        if email and not self.manager.validate_email(email):
            print("⚠️  Warning: Email format may be invalid")
            confirm = input("Continue anyway? (y/n): ").lower()
            if confirm != 'y':
                return
        
        # Get address
        print("\nEnter address (optional, press Enter when done):")
        address = input("  ").strip()
        
        # Get category
        categories = self.manager.get_categories()
        if categories:
            print(f"\nExisting categories: {', '.join(categories)}")
        category = input("Enter category (default: General): ").strip() or "General"
        
        # Get notes
        notes = input("Enter notes (optional): ").strip()
        
        try:
            contact = self.manager.add_contact(name, phone, email, address, notes, category)
            print(f"\n✅ Contact added successfully! ID: {contact.id}")
            self.display_contact_details(contact)
        except ValueError as e:
            print(f"❌ Error: {e}")
    
    def view_all_contacts(self):
        """View all contacts"""
        contacts = self.manager.get_all_contacts()
        
        if not contacts:
            print("\n📋 No contacts found.")
            return
        
        print("\n" + "="*80)
        print(f"{'ALL CONTACTS':^80}")
        print("="*80)
        print(f"{'ID':<8} {'Name':<25} {'Phone':<20} {'Email':<25}")
        print("-"*80)
        
        for contact in contacts:
            email_display = contact.email[:22] + "..." if len(contact.email) > 25 else contact.email
            print(f"{contact.id:<8} {contact.name[:25]:<25} {contact.phone:<20} {email_display:<25}")
        
        print("="*80)
        print(f"Total contacts: {len(contacts)}")
    
    def search_contacts(self):
        """Search for contacts"""
        print("\n--- Search Contacts ---")
        query = input("Enter search query (name/phone/email/address): ").strip()
        
        if not query:
            print("❌ Search query cannot be empty!")
            return
        
        results = self.manager.search_contacts(query)
        
        if not results:
            print(f"\n❌ No contacts found matching '{query}'")
            return
        
        print("\n" + "="*80)
        print(f"SEARCH RESULTS FOR: '{query}'")
        print("="*80)
        print(f"{'ID':<8} {'Name':<25} {'Phone':<20} {'Email':<25}")
        print("-"*80)
        
        for contact in results:
            email_display = contact.email[:22] + "..." if len(contact.email) > 25 else contact.email
            print(f"{contact.id:<8} {contact.name[:25]:<25} {contact.phone:<20} {email_display:<25}")
        
        print("="*80)
        print(f"Found {len(results)} contact(s)")
    
    def view_contact_details(self, contact=None):
        """View detailed information for a contact"""
        if contact is None:
            print("\n--- View Contact Details ---")
            self.view_all_contacts()
            
            try:
                contact_id = int(input("\nEnter contact ID: "))
                contact = self.manager.get_contact(contact_id)
                
                if not contact:
                    print("❌ Contact not found!")
                    return
            except ValueError:
                print("❌ Invalid contact ID!")
                return
        
        print("\n" + "="*60)
        print("CONTACT DETAILS")
        print("="*60)
        print(f"ID:           {contact.id}")
        print(f"Name:         {contact.name}")
        print(f"Phone:        {contact.phone}")
        print(f"Email:        {contact.email or 'N/A'}")
        print(f"Address:      {contact.address or 'N/A'}")
        print(f"Category:     {contact.category}")
        print(f"Notes:        {contact.notes or 'N/A'}")
        print(f"Created:      {contact.created_at}")
        print(f"Last Updated: {contact.updated_at}")
        print("="*60)
    
    def update_contact(self):
        """Update a contact's details"""
        print("\n--- Update Contact ---")
        self.view_all_contacts()
        
        try:
            contact_id = int(input("\nEnter contact ID to update: "))
            contact = self.manager.get_contact(contact_id)
            
            if not contact:
                print("❌ Contact not found!")
                return
            
            print("\nCurrent contact details:")
            self.display_contact_details(contact)
            
            print("\n--- Enter new values (press Enter to keep current value) ---")
            
            # Get new values
            name = input(f"Name [{contact.name}]: ").strip()
            phone = input(f"Phone [{contact.phone}]: ").strip()
            email = input(f"Email [{contact.email}]: ").strip()
            address = input(f"Address [{contact.address}]: ").strip()
            category = input(f"Category [{contact.category}]: ").strip()
            notes = input(f"Notes [{contact.notes}]: ").strip()
            
            # Validate phone if provided
            if phone and not self.manager.validate_phone(phone):
                print("⚠️  Warning: Phone number format may be invalid")
                confirm = input("Continue anyway? (y/n): ").lower()
                if confirm != 'y':
                    return
            
            # Validate email if provided
            if email and not self.manager.validate_email(email):
                print("⚠️  Warning: Email format may be invalid")
                confirm = input("Continue anyway? (y/n): ").lower()
                if confirm != 'y':
                    return
            
            # Build updates dictionary
            updates = {}
            if name: updates['name'] = name
            if phone: updates['phone'] = phone
            if email is not None: updates['email'] = email  # Allow clearing email
            if address is not None: updates['address'] = address
            if category: updates['category'] = category
            if notes is not None: updates['notes'] = notes
            
            if updates:
                try:
                    self.manager.update_contact(contact_id, **updates)
                    print("\n✅ Contact updated successfully!")
                    updated_contact = self.manager.get_contact(contact_id)
                    self.display_contact_details(updated_contact)
                except ValueError as e:
                    print(f"❌ Error: {e}")
            else:
                print("ℹ️  No changes made.")
                
        except ValueError:
            print("❌ Invalid contact ID!")
    
    def delete_contact(self):
        """Delete a contact"""
        print("\n--- Delete Contact ---")
        self.view_all_contacts()
        
        try:
            contact_id = int(input("\nEnter contact ID to delete: "))
            contact = self.manager.get_contact(contact_id)
            
            if not contact:
                print("❌ Contact not found!")
                return
            
            print("\nContact to be deleted:")
            self.display_contact_details(contact)
            
            confirm = input(f"\n⚠️  Are you sure you want to delete '{contact.name}'? (yes/no): ").lower()
            
            if confirm == 'yes':
                if self.manager.delete_contact(contact_id):
                    print("✅ Contact deleted successfully!")
                else:
                    print("❌ Failed to delete contact!")
            else:
                print("ℹ️  Deletion cancelled.")
                
        except ValueError:
            print("❌ Invalid contact ID!")
    
    def view_by_category(self):
        """View contacts by category"""
        print("\n--- View by Category ---")
        
        categories = self.manager.get_categories()
        
        if not categories:
            print("No categories found.")
            return
        
        print("\nAvailable categories:")
        for i, cat in enumerate(categories, 1):
            count = len(self.manager.get_contacts_by_category(cat))
            print(f"  {i}. {cat} ({count} contacts)")
        
        choice = input("\nEnter category number or name: ").strip()
        
        # Try to parse as number
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(categories):
                category = categories[idx]
            else:
                print("❌ Invalid category number!")
                return
        except ValueError:
            # Treat as category name
            category = choice
        
        contacts = self.manager.get_contacts_by_category(category)
        
        if not contacts:
            print(f"\n❌ No contacts found in category '{category}'")
            return
        
        print("\n" + "="*80)
        print(f"CONTACTS IN CATEGORY: {category}")
        print("="*80)
        print(f"{'ID':<8} {'Name':<25} {'Phone':<20} {'Email':<25}")
        print("-"*80)
        
        for contact in contacts:
            email_display = contact.email[:22] + "..." if len(contact.email) > 25 else contact.email
            print(f"{contact.id:<8} {contact.name[:25]:<25} {contact.phone:<20} {email_display:<25}")
        
        print("="*80)
        print(f"Total: {len(contacts)} contact(s)")
    
    def export_contacts(self):
        """Export contacts to CSV"""
        print("\n--- Export Contacts ---")
        
        filename = input("Enter filename (default: contacts_export.csv): ").strip()
        if not filename:
            filename = "contacts_export.csv"
        
        if not filename.endswith('.csv'):
            filename += '.csv'
        
        if self.manager.export_to_csv(filename):
            print(f"✅ Contacts exported successfully to '{filename}'")
            print(f"   Total contacts exported: {len(self.manager.contacts)}")
        else:
            print("❌ Export failed!")
    
    def import_contacts(self):
        """Import contacts from CSV"""
        print("\n--- Import Contacts ---")
        
        filename = input("Enter CSV filename: ").strip()
        
        if not filename:
            print("❌ Filename cannot be empty!")
            return
        
        count = self.manager.import_from_csv(filename)
        if count > 0:
            print(f"✅ Successfully imported {count} contact(s)!")
        else:
            print("❌ No contacts imported. Check the file format.")
    
    def view_statistics(self):
        """View contact statistics"""
        stats = self.manager.get_statistics()
        
        print("\n" + "="*60)
        print("CONTACT STATISTICS")
        print("="*60)
        print(f"Total Contacts:        {stats['total']}")
        print(f"With Email:            {stats['with_email']}")
        print(f"With Address:          {stats['with_address']}")
        
        if stats['categories']:
            print("\nContacts by Category:")
            for category, count in stats['categories'].items():
                print(f"  {category:20s}: {count}")
        
        print("="*60)
    
    def run(self):
        """Main application loop"""
        self.display_banner()
        
        if not self.manager.contacts:
            print("\n💡 Tip: Your contact book is empty. Start by adding a contact!")
        
        while self.running:
            self.display_menu()
            choice = input("\nEnter your choice: ").strip()
            
            if choice == '1':
                self.add_contact()
            elif choice == '2':
                self.view_all_contacts()
            elif choice == '3':
                self.search_contacts()
            elif choice == '4':
                self.view_contact_details()
            elif choice == '5':
                self.update_contact()
            elif choice == '6':
                self.delete_contact()
            elif choice == '7':
                self.view_by_category()
            elif choice == '8':
                self.export_contacts()
            elif choice == '9':
                self.import_contacts()
            elif choice == '10':
                self.view_statistics()
            elif choice == '0':
                print("\n👋 Thank you for using Contact Book!")
                print("All contacts saved automatically. 📇")
                self.running = False
            else:
                print("\n❌ Invalid choice! Please try again.")
            
            if self.running and choice != '0':
                input("\nPress Enter to continue...")


def main():
    """Entry point for CLI application"""
    try:
        app = ContactBookCLI()
        app.run()
    except KeyboardInterrupt:
        print("\n\n👋 Application terminated by user.")
        sys.exit(0)


if __name__ == "__main__":
    main()
