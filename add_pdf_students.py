#!/usr/bin/env python3
"""
Add sample students matching the PDF mockup
"""
from database import Database
from datetime import datetime

# Create database connection
db = Database()

# Students from PDF mockup
students_data = [
    {
        'student_id': '19050513042',
        'first_name': 'Catherine',
        'middle_name': 'Marius',
        'last_name': 'Marco',
        'date_of_birth': '2006-05-12',
        'gender': 'Female',
        'class_name': 'Form 1',
        'stream': 'A',
        'enrollment_date': '2025-01-15',
        'parent_name': 'Maria Marco',
        'parent_phone': '0712345671',
        'address': 'Dar es Salaam'
    },
    {
        'student_id': '19051013052',
        'first_name': 'Fredrick',
        'middle_name': 'Gabriel',
        'last_name': 'Lyamuya',
        'date_of_birth': '2006-10-08',
        'gender': 'Male',
        'class_name': 'Form 1',
        'stream': 'A',
        'enrollment_date': '2025-01-15',
        'parent_name': 'John Lyamuya',
        'parent_phone': '0712345672',
        'address': 'Dar es Salaam'
    },
    {
        'student_id': '19050513068',
        'first_name': 'Omary',
        'middle_name': 'Swaib',
        'last_name': 'Tibailla',
        'date_of_birth': '2006-03-20',
        'gender': 'Male',
        'class_name': 'Form 1',
        'stream': 'B',
        'enrollment_date': '2025-01-15',
        'parent_name': 'Hassan Tibailla',
        'parent_phone': '0712345673',
        'address': 'Dar es Salaam'
    },
    {
        'student_id': '19051013227',
        'first_name': 'Peter',
        'middle_name': 'Charles',
        'last_name': 'Massawe',
        'date_of_birth': '2006-08-15',
        'gender': 'Male',
        'class_name': 'Form 1',
        'stream': 'A',
        'enrollment_date': '2025-01-15',
        'parent_name': 'Charles Massawe',
        'parent_phone': '0712345674',
        'address': 'Dar es Salaam'
    }
]

print("=" * 70)
print("📚 ADDING SAMPLE STUDENTS FROM PDF MOCKUP")
print("=" * 70)
print()

# First, clear any existing students (optional)
import sqlite3
import os

if os.path.exists('school_results.db'):
    response = input("⚠️  Clear existing students first? (y/n): ")
    if response.lower() == 'y':
        conn = sqlite3.connect('school_results.db')
        cursor = conn.cursor()
        cursor.execute("DELETE FROM students")
        conn.commit()
        conn.close()
        print("🗑️  Cleared existing students")
        print()

# Add students
success_count = 0
for idx, student in enumerate(students_data, 1):
    print(f"{idx}. Adding: {student['first_name']} {student['last_name']} ({student['student_id']})")
    success, message = db.add_student(student)
    
    if success:
        print(f"   ✅ {message}")
        success_count += 1
    else:
        print(f"   ❌ Error: {message}")
    print()

print("=" * 70)
print(f"✅ Successfully added {success_count}/{len(students_data)} students")
print("=" * 70)
print()

# Verify
students = db.get_students()
print(f"📊 Total students in database: {len(students)}")
print()

if students:
    print("👥 Students in database:")
    print("-" * 70)
    for s in students:
        full_name = f"{s['first_name']} {s['middle_name']} {s['last_name']}".replace("  ", " ")
        print(f"   {s['student_id']} | {full_name:<30} | {s['gender'][0]} | {s['class_name']} ({s['stream']})")
    print("-" * 70)

print()
print("🚀 Now run the app:")
print("   python main-1.py")
print()
print("   Then click 'Admission' (A button) to see the student list!")
print("=" * 70)
