import tkinter as tk
from tkinter import messagebox

VALID_ID = "Qwerty"
VALID_PASSWORD = "5102006"

# ---------- Define Classes ----------

class Person:
    def __init__(self, id, name):
        self._id = id
        self._name = name

    def get_id(self):
        return self._id

    def get_name(self):
        return self._name

class Student(Person):
    def __init__(self, id, name, major):
        super().__init__(id, name)
        self._major = major
        self._enrolled_course_codes = []

    def get_major(self):
        return self._major

    def enroll_course(self, course_code):
        if course_code not in self._enrolled_course_codes:
            self._enrolled_course_codes.append(course_code)

    def get_enrolled_course_codes(self):
        return list(self._enrolled_course_codes)

    def display_details(self, index=None):
        label = f"Student {index}:" if index is not None else ""
        return f"""{label}
ID: {self.get_id()}
Name: {self.get_name()}
Major: {self.get_major()}
Enrolled Courses: {len(self._enrolled_course_codes)}"""

class Faculty(Person):
    def __init__(self, id, name, department):
        super().__init__(id, name)
        self._department = department
        self._assigned_course_codes = []

    def get_department(self):
        return self._department

    def assign_course(self, course_code):
        if course_code not in self._assigned_course_codes:
            self._assigned_course_codes.append(course_code)

    def get_assigned_course_codes(self):
        return list(self._assigned_course_codes)

    def display_details(self, index=None):
        label = f"Faculty {index}:" if index is not None else ""
        return f"""{label}
ID: {self.get_id()}
Name: {self.get_name()}
Department: {self.get_department()}
Assigned Courses: {len(self._assigned_course_codes)}"""

class Course:
    def __init__(self, code, title, credits, prerequisites=None):
        self._course_code = code
        self._title = title
        self._credits = credits
        self._prerequisite_codes = prerequisites or []
        self._enrolled_student_ids = []
        self._assigned_faculty_id = None

    def get_course_code(self):
        return self._course_code

    def add_student_id(self, sid):
        if sid not in self._enrolled_student_ids:
            self._enrolled_student_ids.append(sid)

    def assign_faculty_id(self, fid):
        self._assigned_faculty_id = fid

    def get_enrolled_student_ids(self):
        return self._enrolled_student_ids

    def get_prerequisite_codes(self):
        return self._prerequisite_codes

    def get_assigned_faculty_id(self):
        return self._assigned_faculty_id

    def display_details(self, index=None):
        label = f"Course {index}:" if index is not None else ""
        return f"""{label}
Code: {self._course_code}
Title: {self._title}
Credits: {self._credits}
Prerequisites: {self._prerequisite_codes}
Enrolled Students: {len(self._enrolled_student_ids)}
Assigned Faculty: {self._assigned_faculty_id}"""

class University:
    def __init__(self):
        self.students = {}
        self.faculty = {}
        self.courses = {}

    def add_student(self, student):
        self.students[student.get_id()] = student

    def add_faculty(self, faculty):
        self.faculty[faculty.get_id()] = faculty

    def add_course(self, course):
        self.courses[course.get_course_code()] = course

    def enroll_student(self, sid, code):
        if sid in self.students and code in self.courses:
            student = self.students[sid]
            course = self.courses[code]
            if all(pr in student.get_enrolled_course_codes() for pr in course.get_prerequisite_codes()):
                student.enroll_course(code)
                course.add_student_id(sid)

    def assign_faculty(self, fid, code):
        if fid in self.faculty and code in self.courses:
            faculty = self.faculty[fid]
            course = self.courses[code]
            faculty.assign_course(code)
            course.assign_faculty_id(fid)

    def display_all(self):
        print("\n--- Students ---")
        for i, s in enumerate(self.students.values(), 1):
            print(s.display_details(i))

        print("\n--- Faculty ---")
        for i, f in enumerate(self.faculty.values(), 1):
            print(f.display_details(i))

        print("\n--- Courses ---")
        for i, c in enumerate(self.courses.values(), 1):
            print(c.display_details(i))

        print("\n--- Course Rosters ---")
        for code, course in self.courses.items():
            print(f"{code} Roster:")
            for sid in course.get_enrolled_student_ids():
                print("    -", self.students[sid].get_name())
            if not course.get_enrolled_student_ids():
                print("    [No students enrolled]")

# ---------- Main Program ----------
def main():
    uni = University()

    # Input Students
    n = int(input("Enter number of students: "))
    for _ in range(n):
        sid = input("Student ID: ")
        name = input("Student Name: ")
        major = input("Major: ")
        uni.add_student(Student(sid, name, major))

    # Input Faculty
    m = int(input("Enter number of faculty: "))
    for _ in range(m):
        fid = input("Faculty ID: ")
        name = input("Faculty Name: ")
        dept = input("Department: ")
        uni.add_faculty(Faculty(fid, name, dept))

    # Input Courses
    k = int(input("Enter number of courses: "))
    for _ in range(k):
        code = input("Course Code: ")
        title = input("Title: ")
        credits = int(input("Credits: "))
        prereqs = input("Prerequisites (comma-separated or blank): ").split(",")
        prereqs = [p.strip() for p in prereqs if p.strip()]
        uni.add_course(Course(code, title, credits, prereqs))

    # Input Enrollments
    e = int(input("Enter number of enrollments: "))
    for _ in range(e):
        sid = input("Student ID to enroll: ")
        code = input("Course Code to enroll in: ")
        uni.enroll_student(sid, code)

    # Input Faculty Assignments
    a = int(input("Enter number of faculty assignments: "))
    for _ in range(a):
        fid = input("Faculty ID to assign: ")
        code = input("Course Code to assign to: ")
        uni.assign_faculty(fid, code)

    # Display All Output
    uni.display_all()

# ---------- Code After Login ----------
def main_program():
    print("Login successful. Launching University Management System...\n")
    main()

# ---------- Login GUI ----------
def login():
    user_id = entry_id.get()
    password = entry_password.get()

    if user_id == VALID_ID and password == VALID_PASSWORD:
        messagebox.showinfo("Login Successful", "Welcome!")
        root.destroy()
        main_program()
    else:
        messagebox.showerror("Login Failed", "Invalid ID or Password")

root = tk.Tk()
root.title("Login")
root.geometry("300x200")
root.resizable(False, False)

tk.Label(root, text="Enter ID:").pack(pady=5)
entry_id = tk.Entry(root)
entry_id.pack(pady=5)

tk.Label(root, text="Enter Password:").pack(pady=5)
entry_password = tk.Entry(root, show="*")
entry_password.pack(pady=5)

tk.Button(root, text="Login", command=login).pack(pady=20)

root.mainloop()
