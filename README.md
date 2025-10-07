markdown# Student Grade Tracker System

A Python-based command-line application for managing student records and calculating GPAs.

## Features
- Add and manage student records
- Create course catalog
- Record grades for students
- Calculate GPAs automatically (4.0 scale)
- Generate comprehensive student reports
- SQLite database for data persistence

## Technologies Used
- Python 3
- SQLite3
- Object-Oriented Programming

## How It Works
The system uses a SQLite database to store:
- Student information (name, email, enrollment date)
- Course catalog (course names, codes, credits)
- Grade records with automatic letter grade conversion

## Installation & Usage
```bash
python student_tracker.py
Database Schema

Students Table: student_id, name, email, enrollment_date
Courses Table: course_id, course_name, course_code, credits
Grades Table: grade_id, student_id, course_id, grade, letter_grade, date_recorded

Grade Scale

A+ (90-100) = 4.0
A (80-89) = 3.7
B (70-79) = 3.0
C (60-69) = 2.0
D (50-59) = 1.0
F (0-49) = 0.0

Features Demonstrated

Database design and normalization
SQL queries and joins
Error handling and data validation
User input processing
GPA calculation algorithms
Report generation

Menu Options

Add Student - Register new students with name and email
Add Course - Create courses with codes and credit hours
Record Grade - Enter grades for students in specific courses
View Student Report - Generate detailed academic reports with GPA
List All Students - Display all students with their current GPAs
List All Courses - Show available course catalog

Example Usage
STUDENT GRADE TRACKER SYSTEM
==================================================
1. Add Student
2. Add Course
3. Record Grade
4. View Student Report
5. List All Students
6. List All Courses
7. Exit
==================================================

Enter your choice (1-7): 1
Enter student name: John Doe
Enter student email: john@example.com
✓ Student 'John Doe' added successfully!
Technical Highlights

Object-Oriented Design: Uses a StudentGradeTracker class for clean code organization
Database Relations: Implements foreign keys and referential integrity
Data Validation: Ensures grades are between 0-100 and prevents duplicate emails
Automated Calculations: Converts numerical grades to letter grades and calculates weighted GPAs
Error Handling: Uses try-except blocks to handle SQLite integrity errors

Future Enhancements

Export reports to PDF or CSV
Add student attendance tracking
Implement grade weighting by assignment type
Create web interface using Flask
Add data visualization for grade distributions

Author
Mogau Sejeng - GitHub | Portfolio
License
This project is open source and available for educational purposes.