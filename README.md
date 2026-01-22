# 📇 Contact Book Application

A comprehensive contact management system with both Command-Line Interface (CLI) and Graphical User Interface (GUI) built using Python. Store, organize, and manage all your contacts efficiently.

## ✨ Features

### Core Features
- 👤 **Contact Management**: Store name, phone, email, and address
- ➕ **Add Contacts**: Create new contacts with detailed information
- 📋 **View Contacts**: Display all contacts in organized lists
- 🔍 **Search Function**: Find contacts by name, phone, email, or address
- ✏️ **Update Contacts**: Edit contact details anytime
- 🗑️ **Delete Contacts**: Remove contacts with confirmation
- 📁 **Categories**: Organize contacts into custom categories
- 📊 **Statistics**: View contact statistics and insights
- 💾 **Auto-Save**: All changes automatically saved to file

### Advanced Features
- 📤 **Export to CSV**: Export all contacts to CSV format
- 📥 **Import from CSV**: Import contacts from CSV files
- 🔖 **Notes**: Add notes to any contact
- 📅 **Timestamps**: Track when contacts were created/updated
- ✅ **Validation**: Email and phone number format validation
- 🎨 **User-Friendly**: Beautiful GUI with intuitive design
- 💻 **CLI Support**: Full-featured command-line interface

## 📁 Project Structure

```
contact-book/
│
├── contact_manager.py     # Core contact management engine
├── contact_cli.py          # Command-line interface
├── contact_gui.py          # Graphical user interface
├── README.md              # This file
├── INSTALLATION_GUIDE.md  # Step-by-step setup guide
├── requirements.txt       # Python dependencies
└── contacts.json          # Auto-generated (contact data)
```

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- tkinter (for GUI - usually pre-installed)

### Installation

1. **Download and extract all files**

2. **Navigate to the project directory:**
   ```bash
   cd contact-book
   ```

3. **Run the application:**

   **GUI Version (Recommended):**
   ```bash
   python contact_gui.py
   ```

   **CLI Version:**
   ```bash
   python contact_cli.py
   ```

## 💻 Usage

### GUI Version

#### Main Interface:
- **Left Panel**: Contact list with search and category filter
- **Right Panel**: Contact details and edit form
- **Bottom Bar**: Statistics and import/export buttons

#### How to Add a Contact:
1. Click **"➕ Add"** button
2. Fill in the form:
   - Name (required)
   - Phone Number (required)
   - Email (optional)
   - Address (optional)
   - Category (default: General)
   - Notes (optional)
3. Click **"💾 Save Contact"**

#### How to Search:
1. Type in the search box at the top
2. Results appear instantly
3. Click on a contact to view details

#### How to Edit:
1. Select a contact from the list
2. Click **"✎ Edit"** button
3. Modify the fields
4. Click **"💾 Save Changes"**

#### How to Delete:
1. Select a contact
2. Click **"🗑️ Delete"**
3. Confirm deletion

### CLI Version

#### Menu Options:
```
1.  Add New Contact
2.  View All Contacts
3.  Search Contacts
4.  View Contact Details
5.  Update Contact
6.  Delete Contact
7.  View by Category
8.  Export to CSV
9.  Import from CSV
10. View Statistics
0.  Exit
```

#### Example - Add Contact:
```
Choose option: 1
Enter name: John Doe
Enter phone number: 555-1234
Enter email: john@example.com
Enter address: 123 Main St
Enter category: Friends
Enter notes: College friend

✅ Contact added successfully!
```

## 📖 Features Guide

### Contact Information
Each contact can store:
- **Name** (required): Full name
- **Phone** (required): Phone number with validation
- **Email** (optional): Email address with validation
- **Address** (optional): Physical or mailing address
- **Category** (optional): Organize contacts (Family, Friends, Work, etc.)
- **Notes** (optional): Any additional information

### Search Functionality
Search works across:
- Contact names (partial match)
- Phone numbers
- Email addresses
- Physical addresses
- Notes

### Categories
- Create custom categories
- View contacts by category
- Statistics per category
- Default category: "General"

### Import/Export
- **Export**: Save all contacts to CSV file
- **Import**: Load contacts from CSV file
- **Format**: Standard CSV with headers
- **Duplicate Prevention**: Won't import duplicate phone numbers

## 🎯 Usage Examples

### Example 1: Create Family Contact
```
Name: Mom
Phone: +1 (555) 123-4567
Email: mom@family.com
Address: 456 Oak Avenue, Springfield, IL 62701
Category: Family
Notes: Birthday: June 15
```

### Example 2: Add Business Contact
```
Name: Sarah Johnson (ABC Corp)
Phone: 555-9876
Email: sjohnson@abccorp.com
Address: 789 Business Park Dr, Suite 200
Category: Work
Notes: Project manager for XYZ initiative
```

### Example 3: Quick Contact
```
Name: Pizza Place
Phone: 555-PIZZA
Email: 
Address: 
Category: Services
Notes: Usual order: Large pepperoni
```

## 🔍 Search Examples

- Search "john" → Finds all Johns
- Search "555" → Finds all numbers with 555
- Search "@gmail" → Finds all Gmail contacts
- Search "work" → Finds work category or work-related notes

## 📊 Statistics

View insights about your contacts:
- Total number of contacts
- Contacts with email addresses
- Contacts with physical addresses
- Breakdown by category
- Creation and update timestamps

## 💾 Data Storage

### File Location
All contacts are stored in `contacts.json` in the same directory as the application.

### File Format
```json
[
  {
    "id": 12345,
    "name": "John Doe",
    "phone": "555-1234",
    "email": "john@example.com",
    "address": "123 Main St",
    "category": "Friends",
    "notes": "College friend",
    "created_at": "2026-01-22 10:30:00",
    "updated_at": "2026-01-22 10:30:00"
  }
]
```

### Backup
**Important**: Regularly backup your `contacts.json` file!

## 🛠️ Customization

### Change Default Category
Edit `contact_manager.py`:
```python
category: str = "Personal"  # Change from "General"
```

### Add Custom Validation
Modify validation methods in `ContactManager` class:
```python
@staticmethod
def validate_phone(phone: str) -> bool:
    # Add your custom validation logic
```

## 🎨 GUI Features

### Visual Design
- Clean, modern interface
- Intuitive layout
- Color-coded action buttons
- Responsive design
- Real-time search

### User Experience
- One-click actions
- Instant feedback
- Confirmation dialogs for destructive actions
- Keyboard navigation support
- Auto-save on all changes

## 📝 CSV Import/Export

### Export Format
```csv
Name,Phone,Email,Address,Category,Notes,Created,Updated
John Doe,555-1234,john@example.com,123 Main St,Friends,College friend,2026-01-22 10:30:00,2026-01-22 10:30:00
```

### Import Guidelines
- File must have header row
- Required fields: Name, Phone
- Duplicate phone numbers are skipped
- All other fields are optional

## 🐛 Troubleshooting

### Common Issues

**1. tkinter not found (GUI won't run)**
```bash
# Ubuntu/Debian
sudo apt-get install python3-tk

# Fedora/RHEL
sudo yum install python3-tkinter
```

**2. Contacts not saving**
- Ensure write permissions in directory
- Check available disk space
- Verify `contacts.json` is not read-only

**3. Import fails**
- Check CSV file format
- Ensure proper headers
- Verify file encoding (UTF-8)

**4. Search not working**
- Search is case-insensitive
- Partial matches are supported
- Check for typos

## 🔒 Privacy & Security

- All data stored locally
- No internet connection required
- No data sent to external servers
- You control your data completely
- Regular backups recommended

## 📦 Dependencies

### Required
- Python 3.7+
- tkinter (GUI only - usually pre-installed)

### Optional
None! Uses only Python standard library.

## 🎓 Tips & Best Practices

1. **Use Categories**: Organize contacts for easy filtering
2. **Add Notes**: Store important details about each contact
3. **Regular Backups**: Export to CSV periodically
4. **Validation**: Let the app validate phone/email formats
5. **Search**: Use search instead of scrolling through long lists
6. **Update Regularly**: Keep contact information current

## 📱 Contact Fields Guide

### Phone Number
- Accepts various formats: 555-1234, (555) 123-4567, +1-555-123-4567
- Validation checks for reasonable format
- Stored as entered
- Must be unique per contact

### Email
- Standard email validation
- Optional field
- Can be used for search

### Address
- Multi-line support
- Freeform text
- Can include city, state, ZIP

### Category
- Custom categories
- Helps organize contacts
- Can be filtered in GUI

### Notes
- Unlimited text
- Store any relevant information
- Searchable

## 🤝 Contributing

Want to enhance this project? Consider adding:
- [ ] Contact photos/avatars
- [ ] Birthday reminders
- [ ] Export to vCard format
- [ ] Contact groups
- [ ] Duplicate detection
- [ ] Backup/restore feature
- [ ] Dark mode theme
- [ ] Contact merge functionality

## 📄 License

This project is open-source and available for educational purposes.

## 👨‍💻 Author

Created as a comprehensive Python project demonstrating:
- Contact management systems
- CRUD operations
- Data persistence with JSON
- GUI development with tkinter
- CLI application development
- Input validation
- Search algorithms
- Import/export functionality

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Review INSTALLATION_GUIDE.md
3. Examine code comments
4. Test with sample data

---

**Keep all your contacts organized! 📇**

Store. Search. Manage.
