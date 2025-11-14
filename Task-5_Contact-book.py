# Contact Book Application
# Task 5: Contact Information Management

class Contact:
    def __init__(self, name, phone, email, address):
        self.name = name
        self.phone = phone
        self.email = email
        self.address = address

    def __str__(self):
        return f"Name: {self.name}, Phone: {self.phone}, Email: {self.email}, Address: {self.address}"

class ContactBook:
    def __init__(self):
        self.contacts = {}

    # Add a new contact
    def add_contact(self):
        print("=========== Add New Contact ===========")
        name = input("Enter Name: ")
        phone = input("Enter Phone: ")
        email = input("Enter Email: ")
        address = input("Enter Address: ")

        new_contact = Contact(name, phone, email, address)
        self.contacts[phone] = new_contact  # Using phone as the unique key
        print("Contact added successfully!\n")

    # View all contacts
    def view_contacts(self):
        print("=========== Contact List ===========")
        if not self.contacts:
            print("No contacts available.")
        else:
            for contact in self.contacts.values():
                print(contact)
        print("\n")

    # Search for a contact by name or phone
    def search_contact(self):
        print("=========== Search Contact ===========")
        search_term = input("Enter Name or Phone to search: ")

        found = False
        for contact in self.contacts.values():
            if search_term.lower() in contact.name.lower() or search_term in contact.phone:
                print(contact)
                found = True

        if not found:
            print("No contact found with that name or phone number.\n")

    # Update a contact's details
    def update_contact(self):
        print("=========== Update Contact ===========")
        phone = input("Enter the phone number of the contact to update: ")

        if phone in self.contacts:
            contact = self.contacts[phone]
            print(f"Current details: {contact}")
            name = input(f"Enter new name (leave blank to keep {contact.name}): ")
            phone = input(f"Enter new phone (leave blank to keep {contact.phone}): ")
            email = input(f"Enter new email (leave blank to keep {contact.email}): ")
            address = input(f"Enter new address (leave blank to keep {contact.address}): ")

            # Update only if new values are provided
            contact.name = name or contact.name
            contact.phone = phone or contact.phone
            contact.email = email or contact.email
            contact.address = address or contact.address
            print("Contact updated successfully!\n")
        else:
            print("No contact found with that phone number.\n")

    # Delete a contact
    def delete_contact(self):
        print("=========== Delete Contact ===========")
        phone = input("Enter the phone number of the contact to delete: ")

        if phone in self.contacts:
            del self.contacts[phone]
            print("Contact deleted successfully!\n")
        else:
            print("No contact found with that phone number.\n")

    # Display menu for user interaction
    def display_menu(self):
        while True:
            print("============ Contact Book Menu ===========")
            print("1. Add Contact")
            print("2. View Contacts")
            print("3. Search Contact")
            print("4. Update Contact")
            print("5. Delete Contact")
            print("6. Exit")

            choice = input("Enter your choice (1-6): ")

            if choice == "1":
                self.add_contact()
            elif choice == "2":
                self.view_contacts()
            elif choice == "3":
                self.search_contact()
            elif choice == "4":
                self.update_contact()
            elif choice == "5":
                self.delete_contact()
            elif choice == "6":
                print("Exiting the Contact Book. Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")

# Main execution
if __name__ == "__main__":
    contact_book = ContactBook()
    contact_book.display_menu()
