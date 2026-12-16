class Contact:
    def __init__(self, name, phone_number):
        self.name = name
        self.phone_number = phone_number
    @staticmethod
    def validate_phone_number(phone_number):
        if phone_number.isdigit() and len(phone_number) == 10:
            return True
        else:
            return False

class ContactList:
    all_contacts = []
    @classmethod
    def add_contact(cls, name, phone_number):
        if Contact.validate_phone_number(phone_number):
            cls.all_contacts.append(Contact(name, phone_number))
        else:
            raise ValueError("Не подходящая длина номера")

ContactList.add_contact("Max", "0777676665")
ContactList.add_contact("Den", "0666776655")

for contact in ContactList.all_contacts:
    print(contact.name, contact.phone_number)

try:
    ContactList.add_contact("Asan", "0505554")
except ValueError as ve:
    print(ve)