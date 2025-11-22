class Course:
    def __init__(self, course_id, title, credits):
        self.course_id = course_id
        self.title = title
        self.credits = credits

    def get_course_info(self):
        return {
            "course_id": self.course_id,
            "title": self.title,
            "credits": self.credits
        }

    def __str__(self):
        return f"{self.title} (ID: {self.course_id}, Credits: {self.credits})"