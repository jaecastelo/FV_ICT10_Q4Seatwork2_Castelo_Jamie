
class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self):
        return f"Hi! I am {self.name} from {self.section}. My favorite subject is {self.favorite_subject}."



c1 = Classmate("Mauri", "Ruby", "Math")
c2 = Classmate("Samantha", "Ruby", "Science")
c3 = Classmate("Queeny", "Ruby", "English")
c4 = Classmate("Vaughn", "Ruby", "Philosophy")
c5 = Classmate("Ebtisam", "Ruby", "Math")

classmates = [c1, c2, c3, c4, c5]


print("\n--- Classmate List ---")
for c in classmates:
    print(c.introduce())


print("\n--- Add New Classmate ---")
name = input("Enter name: ")
section = input("Enter section: ")
favorite_subject = input("Enter favorite subject: ")

new_classmate = Classmate(name, section, favorite_subject)
classmates.append(new_classmate)


print("\n--- Updated Classmate List ---")
for c in classmates:
    print(c.introduce())