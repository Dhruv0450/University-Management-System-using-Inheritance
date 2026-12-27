# University Management System

A menu-driven command-line Python application that manages three kinds of university members (students, professors and administrative staff) using object-oriented programming. It is built to demonstrate inheritance, method overriding and polymorphism.

---

## Features

- Register three types of members: Student, Professor and Administrative Staff
- Each member type stores its own details:
  - Student: course, marks, and an automatically calculated grade
  - Professor: subject and salary
  - Administrative Staff: department and salary
- Prevent duplicate member IDs
- View all members, with each type displaying its own details
- Search a member by ID
- University statistics: total members and a count for each role
- Input validation for empty fields, invalid numbers, non-positive age, negative salary and out-of-range marks

---

## Concepts Practiced

- **Inheritance:** `Student`, `Professor` and `AdministrativeStaff` all inherit from the base class `Person`
- **Method overriding:** subclasses override `get_role()` and `display_details()`
- **Polymorphism:** `view_members()` calls `display_details()` on every member, and each object responds with its own version
- `super().__init__()` and `super().display_details()` to reuse parent class code
- `isinstance()` to check an object's type
- Composition: the `University` class holds a list of member objects
- Methods with default parameters (`show_message=True`)
- Exception handling (`try` / `except ValueError`)
- `if __name__ == "__main__":` entry point
- `while True` menu loop with `break`

---

## Class Structure

```
Person
  |-- Student               (course, marks, calculate_grade)
  |-- Professor             (subject, salary)
  |-- AdministrativeStaff   (department, salary)

University                  (manages a list of Person objects)
```

| Class | Responsibility |
|-------|----------------|
| `Person` | Base class with ID, name and age |
| `Student` | Adds course and marks, and calculates a grade |
| `Professor` | Adds subject and salary |
| `AdministrativeStaff` | Adds department and salary |
| `University` | Registers, lists and searches members, and shows statistics |

---

## Grading Scale (Students)

| Marks | Grade |
|-------|-------|
| 90 and above | A+ |
| 80 - 89.99 | A |
| 70 - 79.99 | B |
| 60 - 69.99 | C |
| 40 - 59.99 | D |
| Below 40 | Fail |

---

## Menu Options

| Choice | Action |
|--------|--------|
| 1 | Register Member |
| 2 | View All Members |
| 3 | Search Member |
| 4 | University Statistics |
| 5 | Exit |

---

## How to Run

1. Make sure Python 3 is installed:
   ```bash
   python --version
   ```
2. Clone this repository or download the file.
3. Run the program:
   ```bash
   python university_management.py
   ```
   *(Replace the filename with whatever you saved the script as.)*

No external libraries are required.

---

## Sample Output

**Registering a student**

```
========== UNIVERSITY MANAGEMENT ==========
1. Register Member
2. View All Members
3. Search Member
4. University Statistics
5. Exit

Enter your choice: 1

===== REGISTER MEMBER =====
1. Student
2. Professor
3. Administrative Staff
Select member type: 1
Enter ID: S101
Enter name: Rahul Sharma
Enter age: 19
Enter course: B.Tech CSE
Enter marks: 85
Student registered successfully!
```

**Viewing members (polymorphism in action)**

```
===== UNIVERSITY MEMBERS =====

-------------------------
Role: Student
ID: S101
Name: Rahul Sharma
Age: 19
Course: B.Tech CSE
Marks: 85.0
Grade: A

-------------------------
Role: Professor
ID: P201
Name: Dr. Mehta
Age: 45
Subject: Mathematics
Salary: Rs. 80000.0
```

**University statistics**

```
===== UNIVERSITY STATISTICS =====
Total members: 3
Students: 1
Professors: 1
Administrative staff: 1
```

**Validation messages**

```
This ID already exists.
Name cannot be empty.
Age must be positive.
Marks must be between 0 and 100.
Invalid numeric input.
Member not found.
```

---

## Known Limitations

- Data is stored in memory only, so all records are lost when the program exits
- Members cannot be updated or deleted after registration
- The member type is validated only after the ID, name and age are entered, so an invalid type is reported late
- The university name ("ABC University") is set in the code but not shown anywhere in the program

---

## Possible Improvements

- Add update and delete options
- Save and load members using a JSON file
- Validate the member type immediately after it is selected
- Add search by name or by role
- Use abstract base classes (`abc` module) to enforce `get_role()` and `display_details()`
- Add courses and link students and professors to them
- Build a GUI or web version

---

## Tech

- **Language:** Python 3
- **Paradigm:** Object-oriented programming
- **Type:** Command-line application

---

## Author

**Dhruv Mahajan**
- GitHub: [Dhruv0450](https://github.com/Dhruv0450)
- LinkedIn: [Dhruv Mahajan](https://www.linkedin.com/in/dhruv-mahajan-0a15213a0/)

---

If you found this useful, consider giving the repo a star.
