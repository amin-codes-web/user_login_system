
"""
Challenge 14: Inheritance and Polymorphism
Licence MIT 2026, Rushita Amin
"""

from AppUser import AppUser


# AdminUser inherits from AppUser
class AdminUser(AppUser):

    def __init__(self, user_name, contact, user_role, user_id):

        # Call parent class constructor
        super().__init__(user_name, contact)

        self.user_role = user_role
        self.user_id = user_id

    # Get user role
    def get_user_role(self):
        return self.user_role

    # Get user ID
    def get_user_id(self):
        return self.user_id

    # Display user information
    def display_data(self):

        super().display_data()

        print(f'User Role: {self.user_role}')
        print(f'User ID: {self.user_id}')
