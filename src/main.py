"""
Student Manager — DevOps Lab 5
Module: Main Application
"""
import sys

from student import Student

# Hiển thị tiếng Việt đúng trên console Windows
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def add_student(students, student):
    """Thêm sinh viên mới vào danh sách (bỏ qua nếu trùng mã)."""
    for s in students:
        if s.student_id == student.student_id:
            print(f"Mã sinh viên {student.student_id} đã tồn tại!")
            return students
    students.append(student)
    print(f"Đã thêm sinh viên: {student}")
    return students


def search_student(students, keyword):
    """Tìm sinh viên theo tên hoặc mã (không phân biệt hoa/thường)."""
    keyword = keyword.lower()
    return [
        student for student in students
        if keyword in student.name.lower() or keyword in student.student_id.lower()
    ]


def main():
    print("=" * 50)
    print("STUDENT MANAGER — DevOps Lab 5")
    print("=" * 50)

    students = [
        Student("SV001", "Nguyen Van A", 20, 8.5),
        Student("SV002", "Tran Thi B", 21, 9.0),
        Student("SV003", "Le Van C", 19, 7.5),
    ]

    # Thêm sinh viên mới
    students = add_student(students, Student("SV004", "Pham Thi D", 22, 8.0))

    print("\n=== DANH SACH SINH VIEN ===")
    for student in students:
        print(f"  {student}")
    print(f"\nTotal: {len(students)} students")

    # Tìm kiếm sinh viên
    print("\n--- Tìm kiếm: 'Van' ---")
    for student in search_student(students, "Van"):
        print(f"  {student}")


if __name__ == "__main__":
    main()
