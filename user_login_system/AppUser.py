
"""
Challenge 14: Inheritance and Polymorphism
Licence MIT 2026, Rushita Amin
"""

from datetime import datetime


# AppUser parent class
class AppUser:

    def __init__(self, user_name, contact):

        self.user_name = user_name
        self.contact = contact
        self.last_seen = None

    # Get username
    def get_user_name(self):
        return self.user_name

    # Set last seen timestamp
    def set_last_seen(self):
        self.last_seen = datetime.now()

    # Display user information
    def display_data(self):

        print(f'User Name: {self.user_name}')
        print(f'Contact: {self.contact}')
        print(f'Last Seen: {self.last_seen}')
