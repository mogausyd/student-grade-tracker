import sqlite3
from datetime import datetime

class StudentGradeTracker:
    def __init__(self, db_name="student_grades.db"):
        """Initialize the database connection"""
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_tables()
    
    def create_tables(self):
        """Create the necessary database tables"""
        # Students table
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS students (
                student_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE,
                enrollment_date TEXT
            )
        ''')
        
        # Courses table
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS courses (
                course_id INTEGER PRIMARY KEY AUTOINCREMENT,
                course_name TEXT NOT NULL,
                course_code TEXT UNIQUE NOT NULL,
                credits INTEGER DEFAULT 3
            )
        ''')
        
        # Grades table
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS grades (
                grade_id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER,
                course_id INTEGER,
                grade REAL CHECK(grade >= 0 AND grade <= 100),
                letter_grade TEXT,
                date_recorded TEXT,
                FOREIGN KEY (student_id) REFERENCES students (student_id),
                FOREIGN KEY (course_id) REFERENCES courses (course_id)
            )
        ''')
        
        self.conn.commit()
    
    def add_student(self, name, email):
        """Add a new student to the database"""
        try:
            enrollment_date = datetime.now().strftime("%Y-%m-%d")
            self.cursor.execute('''
                INSERT INTO students (name, email, enrollment_date)
                VALUES (?, ?, ?)
            ''', (name, email, enrollment_date))
            self.conn.commit()
            print(f"✓ Student '{name}' added successfully!")
            return self.cursor.lastrowid
        except sqlite3.IntegrityError:
            print("✗ Error: Email already exists!")
            return None
    
    def add_course(self, course_name, course_code, credits=3):
        """Add a new course to the database"""
        try:
            self.cursor.execute('''
                INSERT INTO courses (course_name, course_code, credits)
                VALUES (?, ?, ?)
            ''', (course_name, course_code, credits))
            self.conn.commit()
            print(f"✓ Course '{course_name}' ({course_code}) added successfully!")
            return self.cursor.lastrowid
        except sqlite3.IntegrityError:
            print("✗ Error: Course code already exists!")
            return None
    
    def calculate_letter_grade(self, score):
        """Convert numerical grade to letter grade"""
        if score >= 90:
            return 'A+'
        elif score >= 80:
            return 'A'
        elif score >= 70:
            return 'B'
        elif score >= 60:
            return 'C'
        elif score >= 50:
            return 'D'
        else:
            return 'F'
    
    def add_grade(self, student_id, course_id, grade):
        """Record a grade for a student in a course"""
        if grade < 0 or grade > 100:
            print("✗ Error: Grade must be between 0 and 100!")
            return None
        
        letter_grade = self.calculate_letter_grade(grade)
        date_recorded = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        try:
            self.cursor.execute('''
                INSERT INTO grades (student_id, course_id, grade, letter_grade, date_recorded)
                VALUES (?, ?, ?, ?, ?)
            ''', (student_id, course_id, grade, letter_grade, date_recorded))
            self.conn.commit()
            print(f"✓ Grade {grade} ({letter_grade}) recorded successfully!")
            return self.cursor.lastrowid
        except sqlite3.IntegrityError:
            print("✗ Error: Invalid student or course ID!")
            return None
    
    def calculate_gpa(self, student_id):
        """Calculate GPA for a student (4.0 scale)"""
        self.cursor.execute('''
            SELECT g.grade, c.credits
            FROM grades g
            JOIN courses c ON g.course_id = c.course_id
            WHERE g.student_id = ?
        ''', (student_id,))
        
        results = self.cursor.fetchall()
        
        if not results:
            return 0.0
        
        total_points = 0
        total_credits = 0
        
        for grade, credits in results:
            # Convert percentage to 4.0 scale
            if grade >= 90:
                grade_point = 4.0
            elif grade >= 80:
                grade_point = 3.7
            elif grade >= 70:
                grade_point = 3.0
            elif grade >= 60:
                grade_point = 2.0
            elif grade >= 50:
                grade_point = 1.0
            else:
                grade_point = 0.0
            
            total_points += grade_point * credits
            total_credits += credits
        
        return round(total_points / total_credits, 2) if total_credits > 0 else 0.0
    
    def get_student_report(self, student_id):
        """Generate a comprehensive report for a student"""
        # Get student info
        self.cursor.execute('SELECT name, email FROM students WHERE student_id = ?', (student_id,))
        student = self.cursor.fetchone()
        
        if not student:
            print("✗ Student not found!")
            return
        
        print(f"\n{'='*60}")
        print(f"STUDENT REPORT")
        print(f"{'='*60}")
        print(f"Name: {student[0]}")
        print(f"Email: {student[1]}")
        print(f"GPA: {self.calculate_gpa(student_id)}")
        print(f"{'='*60}\n")
        
        # Get grades
        self.cursor.execute('''
            SELECT c.course_name, c.course_code, g.grade, g.letter_grade, g.date_recorded
            FROM grades g
            JOIN courses c ON g.course_id = c.course_id
            WHERE g.student_id = ?
            ORDER BY g.date_recorded DESC
        ''', (student_id,))
        
        grades = self.cursor.fetchall()
        
        if grades:
            print(f"{'Course':<30} {'Code':<10} {'Grade':<8} {'Letter':<8} {'Date'}")
            print(f"{'-'*80}")
            for course_name, course_code, grade, letter, date in grades:
                print(f"{course_name:<30} {course_code:<10} {grade:<8.1f} {letter:<8} {date}")
        else:
            print("No grades recorded yet.")
        
        print(f"\n{'='*60}\n")
    
    def list_all_students(self):
        """Display all students with their GPAs"""
        self.cursor.execute('SELECT student_id, name, email FROM students')
        students = self.cursor.fetchall()
        
        if not students:
            print("No students found!")
            return
        
        print(f"\n{'ID':<5} {'Name':<25} {'Email':<30} {'GPA':<6}")
        print(f"{'-'*70}")
        
        for student_id, name, email in students:
            gpa = self.calculate_gpa(student_id)
            print(f"{student_id:<5} {name:<25} {email:<30} {gpa:<6}")
        print()
    
    def list_all_courses(self):
        """Display all available courses"""
        self.cursor.execute('SELECT course_id, course_name, course_code, credits FROM courses')
        courses = self.cursor.fetchall()
        
        if not courses:
            print("No courses found!")
            return
        
        print(f"\n{'ID':<5} {'Course Name':<30} {'Code':<10} {'Credits'}")
        print(f"{'-'*60}")
        
        for course_id, course_name, course_code, credits in courses:
            print(f"{course_id:<5} {course_name:<30} {course_code:<10} {credits}")
        print()
    
    def close(self):
        """Close the database connection"""
        self.conn.close()


def main():
    """Main program loop with menu"""
    tracker = StudentGradeTracker()
    
    while True:
        print("\n" + "="*50)
        print("STUDENT GRADE TRACKER SYSTEM")
        print("="*50)
        print("1. Add Student")
        print("2. Add Course")
        print("3. Record Grade")
        print("4. View Student Report")
        print("5. List All Students")
        print("6. List All Courses")
        print("7. Exit")
        print("="*50)
        
        choice = input("\nEnter your choice (1-7): ").strip()
        
        if choice == '1':
            name = input("Enter student name: ").strip()
            email = input("Enter student email: ").strip()
            if name and email:
                tracker.add_student(name, email)
            else:
                print("✗ Name and email are required!")
        
        elif choice == '2':
            course_name = input("Enter course name: ").strip()
            course_code = input("Enter course code: ").strip()
            credits = input("Enter credits (default 3): ").strip()
            credits = int(credits) if credits else 3
            if course_name and course_code:
                tracker.add_course(course_name, course_code, credits)
            else:
                print("✗ Course name and code are required!")
        
        elif choice == '3':
            tracker.list_all_students()
            student_id = input("Enter student ID: ").strip()
            tracker.list_all_courses()
            course_id = input("Enter course ID: ").strip()
            grade = input("Enter grade (0-100): ").strip()
            
            if student_id and course_id and grade:
                try:
                    tracker.add_grade(int(student_id), int(course_id), float(grade))
                except ValueError:
                    print("✗ Invalid input! Please enter valid numbers.")
            else:
                print("✗ All fields are required!")
        
        elif choice == '4':
            tracker.list_all_students()
            student_id = input("Enter student ID: ").strip()
            if student_id:
                try:
                    tracker.get_student_report(int(student_id))
                except ValueError:
                    print("✗ Invalid student ID!")
            else:
                print("✗ Student ID is required!")
        
        elif choice == '5':
            tracker.list_all_students()
        
        elif choice == '6':
            tracker.list_all_courses()
        
        elif choice == '7':
            print("\nThank you for using Student Grade Tracker!")
            tracker.close()
            break
        
        else:
            print("✗ Invalid choice! Please enter 1-7.")


if __name__ == "__main__":
    main()