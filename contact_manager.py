"""
Contact Manager Module
Handles all contact-related operations including CRUD and persistence
"""

import json
import os
import re
from datetime import datetime
from typing import List, Dict, Optional


class Contact:
    """Represents a single contact with all details"""
    
    def __init__(self, name: str, phone: str, email: str = "", address: str = "",
                 contact_id: Optional[int] = None, notes: str = "", category: str = "General"):
        self.id = contact_id if contact_id is not None else id(self)
        self.name = name.strip()
        self.phone = phone.strip()
        self.email = email.strip()
        self.address = address.strip()
        self.notes = notes.strip()
        self.category = category.strip()
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.updated_at = self.created_at
    
    def to_dict(self) -> Dict:
        """Convert contact to dictionary for JSON serialization"""
        return {
            'id': self.id,
            'name': self.name,
            'phone': self.phone,
            'email': self.email,
            'address': self.address,
            'notes': self.notes,
            'category': self.category,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Contact':
        """Create contact from dictionary"""
        contact = cls(
            name=data['name'],
            phone=data['phone'],
            email=data.get('email', ''),
            address=data.get('address', ''),
            contact_id=data.get('id'),
            notes=data.get('notes', ''),
            category=data.get('category', 'General')
        )
        contact.created_at = data.get('created_at', contact.created_at)
        contact.updated_at = data.get('updated_at', contact.updated_at)
        return contact
    
    def update_timestamp(self):
        """Update the last modified timestamp"""
        self.updated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def __str__(self) -> str:
        return f"{self.name} - {self.phone}"
    
    def __repr__(self) -> str:
        return f"Contact(name='{self.name}', phone='{self.phone}', email='{self.email}')"


class ContactManager:
    """Manages the collection of contacts and handles persistence"""
    
    def __init__(self, filename: str = "contacts.json"):
        self.filename = filename
        self.contacts: List[Contact] = []
        self.load_contacts()
    
    def add_contact(self, name: str, phone: str, email: str = "", 
                   address: str = "", notes: str = "", category: str = "General") -> Contact:
        """Add a new contact to the list"""
        # Validate required fields
        if not name.strip():
            raise ValueError("Name cannot be empty")
        if not phone.strip():
            raise ValueError("Phone number cannot be empty")
        
        # Check for duplicate phone number
        if self.find_by_phone(phone):
            raise ValueError(f"Contact with phone number {phone} already exists")
        
        contact = Contact(name, phone, email, address, notes=notes, category=category)
        self.contacts.append(contact)
        self.save_contacts()
        return contact
    
    def get_contact(self, contact_id: int) -> Optional[Contact]:
        """Get a contact by its ID"""
        for contact in self.contacts:
            if contact.id == contact_id:
                return contact
        return None
    
    def update_contact(self, contact_id: int, **kwargs) -> bool:
        """Update a contact's properties"""
        contact = self.get_contact(contact_id)
        if not contact:
            return False
        
        # Check if updating phone to a duplicate
        if 'phone' in kwargs and kwargs['phone'] != contact.phone:
            existing = self.find_by_phone(kwargs['phone'])
            if existing and existing.id != contact_id:
                raise ValueError(f"Contact with phone number {kwargs['phone']} already exists")
        
        for key, value in kwargs.items():
            if hasattr(contact, key) and key not in ['id', 'created_at']:
                setattr(contact, key, value.strip() if isinstance(value, str) else value)
        
        contact.update_timestamp()
        self.save_contacts()
        return True
    
    def delete_contact(self, contact_id: int) -> bool:
        """Delete a contact by its ID"""
        contact = self.get_contact(contact_id)
        if contact:
            self.contacts.remove(contact)
            self.save_contacts()
            return True
        return False
    
    def get_all_contacts(self, sort_by: str = 'name') -> List[Contact]:
        """Get all contacts, optionally sorted"""
        if sort_by == 'name':
            return sorted(self.contacts, key=lambda c: c.name.lower())
        elif sort_by == 'phone':
            return sorted(self.contacts, key=lambda c: c.phone)
        elif sort_by == 'category':
            return sorted(self.contacts, key=lambda c: c.category.lower())
        else:
            return self.contacts
    
    def search_contacts(self, query: str) -> List[Contact]:
        """Search contacts by name, phone, email, or address"""
        query = query.lower().strip()
        if not query:
            return []
        
        results = []
        for contact in self.contacts:
            if (query in contact.name.lower() or
                query in contact.phone or
                query in contact.email.lower() or
                query in contact.address.lower() or
                query in contact.notes.lower()):
                results.append(contact)
        
        return results
    
    def find_by_name(self, name: str) -> List[Contact]:
        """Find contacts by name (partial match)"""
        name = name.lower().strip()
        return [c for c in self.contacts if name in c.name.lower()]
    
    def find_by_phone(self, phone: str) -> Optional[Contact]:
        """Find a contact by exact phone number"""
        phone = phone.strip()
        for contact in self.contacts:
            if contact.phone == phone:
                return contact
        return None
    
    def find_by_email(self, email: str) -> Optional[Contact]:
        """Find a contact by exact email"""
        email = email.lower().strip()
        for contact in self.contacts:
            if contact.email.lower() == email:
                return contact
        return None
    
    def get_contacts_by_category(self, category: str) -> List[Contact]:
        """Get all contacts in a specific category"""
        category = category.strip()
        return [c for c in self.contacts if c.category == category]
    
    def get_categories(self) -> List[str]:
        """Get list of all unique categories"""
        categories = set(c.category for c in self.contacts)
        return sorted(list(categories))
    
    def save_contacts(self):
        """Save contacts to JSON file"""
        data = [contact.to_dict() for contact in self.contacts]
        try:
            with open(self.filename, 'w') as f:
                json.dump(data, f, indent=2)
        except IOError as e:
            raise IOError(f"Failed to save contacts: {e}")
    
    def load_contacts(self):
        """Load contacts from JSON file"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    data = json.load(f)
                    self.contacts = [Contact.from_dict(contact_data) for contact_data in data]
            except (json.JSONDecodeError, KeyError) as e:
                print(f"Warning: Could not load contacts file: {e}")
                self.contacts = []
        else:
            self.contacts = []
    
    def export_to_csv(self, filename: str = "contacts_export.csv") -> bool:
        """Export contacts to CSV file"""
        try:
            import csv
            with open(filename, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(['Name', 'Phone', 'Email', 'Address', 'Category', 'Notes', 'Created', 'Updated'])
                for contact in self.get_all_contacts():
                    writer.writerow([
                        contact.name,
                        contact.phone,
                        contact.email,
                        contact.address,
                        contact.category,
                        contact.notes,
                        contact.created_at,
                        contact.updated_at
                    ])
            return True
        except Exception as e:
            print(f"Export failed: {e}")
            return False
    
    def import_from_csv(self, filename: str) -> int:
        """Import contacts from CSV file. Returns number of contacts imported."""
        try:
            import csv
            count = 0
            with open(filename, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    try:
                        # Skip if phone already exists
                        if not self.find_by_phone(row.get('Phone', '')):
                            self.add_contact(
                                name=row.get('Name', ''),
                                phone=row.get('Phone', ''),
                                email=row.get('Email', ''),
                                address=row.get('Address', ''),
                                notes=row.get('Notes', ''),
                                category=row.get('Category', 'General')
                            )
                            count += 1
                    except ValueError:
                        continue
            return count
        except Exception as e:
            print(f"Import failed: {e}")
            return 0
    
    def get_statistics(self) -> Dict:
        """Get statistics about contacts"""
        total = len(self.contacts)
        with_email = sum(1 for c in self.contacts if c.email)
        with_address = sum(1 for c in self.contacts if c.address)
        categories = self.get_categories()
        
        category_counts = {}
        for cat in categories:
            category_counts[cat] = len(self.get_contacts_by_category(cat))
        
        return {
            'total': total,
            'with_email': with_email,
            'with_address': with_address,
            'categories': category_counts
        }
    
    @staticmethod
    def validate_email(email: str) -> bool:
        """Validate email format"""
        if not email:
            return True  # Email is optional
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @staticmethod
    def validate_phone(phone: str) -> bool:
        """Validate phone number (basic validation)"""
        if not phone:
            return False
        # Remove common separators
        clean_phone = re.sub(r'[\s\-\(\)]+', '', phone)
        # Check if it contains only digits and is reasonable length
        return clean_phone.isdigit() and 7 <= len(clean_phone) <= 15
    
    @staticmethod
    def format_phone(phone: str) -> str:
        """Format phone number for display"""
        # Remove all non-digits
        digits = re.sub(r'\D', '', phone)
        
        # Format based on length
        if len(digits) == 10:
            return f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"
        elif len(digits) == 11 and digits[0] == '1':
            return f"+1 ({digits[1:4]}) {digits[4:7]}-{digits[7:]}"
        else:
            return phone  # Return original if can't format
