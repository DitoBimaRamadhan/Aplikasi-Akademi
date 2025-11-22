class User:
    def __init__(self, user_id, name, email):
        self.id = user_id
        self.name = name
        self.email = email

    def get_info(self):
        return f"User ID: {self.id}, Name: {self.name}, Email: {self.email}"

    def update_email(self, new_email):
        self.email = new_email
        return f"Email updated to: {self.email}"