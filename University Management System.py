
class Person:

    def __init__(self, person_id, name, age):
        self.person_id = person_id
        self.name = name
        self.age = age

    def display_details(self):
        print("ID:", self.person_id)
        print("Name:", self.name)
        print("Age:", self.age)

    def get_role(self):
        return "Person"


class Student(Person):

    def __init__(self, person_id, name, age, course, marks):
        super().__init__(person_id, name, age)
        self.course = course
        self.marks = marks

    def get_role(self):
        return "Student"

    def calculate_grade(self):

        if self.marks >= 90:
            return "A+"
        elif self.marks >= 80:
            return "A"
        elif self.marks >= 70:
            return "B"
        elif self.marks >= 60:
            return "C"
        elif self.marks >= 40:
            return "D"
        else:
            return "Fail"

    def display_details(self):
        super().display_details()
        print("Course:", self.course)
        print("Marks:", self.marks)
        print("Grade:", self.calculate_grade())


class Professor(Person):

    def __init__(self, person_id, name, age, subject, salary):
        super().__init__(person_id, name, age)
        self.subject = subject
        self.salary = salary

    def get_role(self):
        return "Professor"

    def display_details(self):
        super().display_details()
        print("Subject:", self.subject)
        print("Salary: Rs.", self.salary)


class AdministrativeStaff(Person):

    def __init__(self, person_id, name, age, department, salary):
        super().__init__(person_id, name, age)
        self.department = department
        self.salary = salary

    def get_role(self):
        return "Administrative Staff"

    def display_details(self):
        super().display_details()
        print("Department:", self.department)
        print("Salary: Rs.", self.salary)


class University:

    def __init__(self, university_name):
        self.university_name = university_name
        self.members = []

    def add_member(self):

        print("\n===== REGISTER MEMBER =====")

        print("1. Student")
        print("2. Professor")
        print("3. Administrative Staff")

        choice = input("Select member type: ").strip()

        person_id = input("Enter ID: ").strip()

        if not person_id:
            print("ID cannot be empty.")
            return

        if self.search_member(person_id, show_message=False):
            print("This ID already exists.")
            return

        name = input("Enter name: ").strip()

        if not name:
            print("Name cannot be empty.")
            return

        try:
            age = int(input("Enter age: "))

            if age <= 0:
                print("Age must be positive.")
                return

            if choice == "1":

                course = input("Enter course: ").strip()

                if not course:
                    print("Course cannot be empty.")
                    return

                marks = float(input("Enter marks: "))

                if not 0 <= marks <= 100:
                    print("Marks must be between 0 and 100.")
                    return

                member = Student(
                    person_id, name, age, course, marks
                )

            elif choice == "2":

                subject = input("Enter subject: ").strip()
                salary = float(input("Enter salary: "))

                if not subject or salary < 0:
                    print("Invalid subject or salary.")
                    return

                member = Professor(
                    person_id, name, age, subject, salary
                )

            elif choice == "3":

                department = input("Enter department: ").strip()
                salary = float(input("Enter salary: "))

                if not department or salary < 0:
                    print("Invalid department or salary.")
                    return

                member = AdministrativeStaff(
                    person_id, name, age, department, salary
                )

            else:
                print("Invalid member type.")
                return

            self.members.append(member)

            print(member.get_role(), "registered successfully!")

        except ValueError:
            print("Invalid numeric input.")

    def view_members(self):

        print("\n===== UNIVERSITY MEMBERS =====")

        if not self.members:
            print("No members registered.")
            return

        for member in self.members:

            print("\n-------------------------")
            print("Role:", member.get_role())

            # Polymorphism: each class displays its own details.
            member.display_details()

    def search_member(self, person_id, show_message=True):

        for member in self.members:

            if member.person_id == person_id:

                if show_message:
                    print("\nMember found!")
                    print("Role:", member.get_role())
                    member.display_details()

                return member

        if show_message:
            print("Member not found.")

        return None

    def search_menu(self):

        person_id = input("Enter member ID: ").strip()
        self.search_member(person_id)

    def show_statistics(self):

        students = 0
        professors = 0
        staff = 0

        for member in self.members:

            if isinstance(member, Student):
                students += 1

            elif isinstance(member, Professor):
                professors += 1

            elif isinstance(member, AdministrativeStaff):
                staff += 1

        print("\n===== UNIVERSITY STATISTICS =====")
        print("Total members:", len(self.members))
        print("Students:", students)
        print("Professors:", professors)
        print("Administrative staff:", staff)


def main():

    university = University("ABC University")

    while True:

        print("\n========== UNIVERSITY MANAGEMENT ==========")
        print("1. Register Member")
        print("2. View All Members")
        print("3. Search Member")
        print("4. University Statistics")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            university.add_member()

        elif choice == "2":
            university.view_members()

        elif choice == "3":
            university.search_menu()

        elif choice == "4":
            university.show_statistics()

        elif choice == "5":
            print("Thank you for using University Management System!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
