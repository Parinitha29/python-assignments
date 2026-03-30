class Instructor:
    def __init__(self):
        self.__name = None
        self.__technology_skills = []
        self.__experience = 0
        self.__avg_feedback = 0.0

    def set_details(self, name, skills, experience, feedback):
        self.__name = name
        self.__technology_skills = skills
        self.__experience = experience
        self.__avg_feedback = feedback

    def check_eligibility(self):
        if (self.__experience > 3 and self.__avg_feedback >= 4.5) or \
           (self.__experience <= 3 and self.__avg_feedback >= 4.0):
            return True
        return False

    def allocate_course(self, technology):
        if self.check_eligibility() and technology in self.__technology_skills:
            return True
        return False

    def display(self):
        print("Name:", self.__name)
        print("Skills:", self.__technology_skills)
        print("Experience:", self.__experience)
        print("Feedback:", self.__avg_feedback)

# Example usage
inst1 = Instructor()
inst1.set_details("Alice", ["Python", "Data Science"], 4, 4.6)

print("Eligible:", inst1.check_eligibility())
print("Allocate Python:", inst1.allocate_course("Python"))
print("Allocate Java:", inst1.allocate_course("Java"))
