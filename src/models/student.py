class Student:
    def __init__(self, id, name, email, nim, major):
        self.id = id
        self.name = name 
        self.email = email
        self.nim = nim
        self.major = major
        
    def display_info(self):
        return f"ID: {self.id}\nName: {self.name}\nEmail: {self.email}\nNIM: {self.nim}\nMajor: {self.major}"
