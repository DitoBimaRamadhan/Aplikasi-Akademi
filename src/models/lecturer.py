class Lecturer:
    def __init__(self, id, name, email, nip, department):
        self.id = id
        self.name = name
        self.email = email
        self.nip = nip
        self.department = department
        
    def display_info(self):
        return f"ID: {self.id}\nName: {self.name}\nEmail: {self.email}\nNIP: {self.nip}\nDepartment: {self.department}"
