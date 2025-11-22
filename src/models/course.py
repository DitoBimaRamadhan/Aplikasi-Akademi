class Course:
    def __init__(self, code, name, credits):
        self.code = code
        self.name = name
        self.credits = credits
        
    def display_info(self):
        return f"Course Code: {self.code}\nName: {self.name}\nCredits: {self.credits}"
