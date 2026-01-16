import sys

def calculate_attendance(classes_held, classes_attended):
    percentage = (classes_attended / classes_held) * 100
    return percentage

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python attendance.py <classes_held> <classes_attended>")
        sys.exit(1)

    classes_held = int(sys.argv[1])
    classes_attended = int(sys.argv[2])

    attendance_percentage = calculate_attendance(classes_held, classes_attended)

    print(f"Attendance Percentage: {attendance_percentage:.2f}%")

    if attendance_percentage >= 75:
        print("Status: Eligible")
    else:
        print("Status: Not Eligible")
