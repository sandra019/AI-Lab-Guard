# #
#
# import os
# import sys
# import django
# import cv2
# import face_recognition
# import numpy as np
#
# # ✅ Add the parent directory containing the Django project
# sys.path.append(r"C:\Users\skagg\PycharmProjects\lab_guard")
#
# # ✅ Use your actual Django settings module name
# os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'lab_guard.settings')
#
# # ✅ Initialize Django
# django.setup()
#
# # ✅ Import models after Django setup
# from myapp.models import Student
#
#
# def load_known_faces():
#     known_encodings = []
#     known_names = []
#
#     MEDIA_ROOT = r"C:\Users\skagg\PycharmProjects\lab_guard\media"
#
#     print("🔍 Loading student face encodings from database...")
#
#     for student in Student.objects.all():
#         try:
#             print(f"🧠 {student.name} photo value:", student.photo)
#
#             # ✅ Remove '/media/' prefix if present
#             photo_path = student.photo
#             if photo_path.startswith("/media/"):
#                 photo_path = photo_path[len("/media/"):]
#
#             # Combine with MEDIA_ROOT
#             photo_path = os.path.join(MEDIA_ROOT, photo_path)
#
#             if os.path.exists(photo_path):
#                 image = face_recognition.load_image_file(photo_path)
#                 encodings = face_recognition.face_encodings(image)
#                 if encodings:
#                     known_encodings.append(encodings[0])
#                     known_names.append(student.name)
#                     print(f"✅ Loaded face for: {student.name}")
#                 else:
#                     print(f"⚠️ No face found in photo for: {student.name}")
#             else:
#                 print(f"⚠️ Photo not found at path: {photo_path}")
#
#         except Exception as e:
#             print(f"❌ Error processing {student.name}: {e}")
#
#     print(f"\n✅ Total loaded faces: {len(known_encodings)}")
#     return known_encodings, known_names
#
#
#
#
# def open_camera_and_match_student():
#     known_encodings, known_names = load_known_faces()
#
#     if not known_encodings:
#         print("⚠️ No known faces found. Please add student photos first.")
#         return
#
#     cap = cv2.VideoCapture(0)
#     print("📷 Camera started. Press 'q' to quit.")
#
#     recognized_faces = set()  # 👈 Track already recognized faces
#
#     while True:
#         ret, frame = cap.read()
#         if not ret:
#             print("⚠️ Failed to capture frame from camera.")
#             break
#
#         rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#
#         face_locations = face_recognition.face_locations(rgb_frame)
#         face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)
#
#         for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):
#             distances = face_recognition.face_distance(known_encodings, face_encoding)
#             best_match_index = np.argmin(distances) if len(distances) > 0 else None
#             name = "Unknown"
#
#             if best_match_index is not None and distances[best_match_index] < 0.5:
#                 name = known_names[best_match_index]
#                 color = (0, 255, 0)
#                 cv2.putText(frame, f"Matched: {name}", (left, top - 10),
#                             cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
#
#                 # ✅ Print to terminal only once per student
#                 if name not in recognized_faces:
#                     recognized_faces.add(name)
#                     print(f"✅ Face matched: {name}")
#
#             else:
#                 name = "Unknown"
#                 color = (0, 0, 255)
#                 cv2.putText(frame, "Not Recognized", (left, top - 10),
#                             cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
#                 # Optional: print unrecognized faces
#                 # print("❌ Face not recognized")
#
#             cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
#
#         cv2.imshow("🎓 Student Verification", frame)
#
#         if cv2.waitKey(1) & 0xFF == ord('q'):
#             break
#
#     cap.release()
#     cv2.destroyAllWindows()
#     print("👋 Camera closed.")
#
#
# if __name__ == "__main__":
#     open_camera_and_match_student()
#
#
#
#

import os
import sys
import django
import cv2
import face_recognition
import numpy as np
from datetime import datetime

# ✅ Add the parent directory containing the Django project
sys.path.append(r"C:\Users\skagg\PycharmProjects\lab_guard")

# ✅ Use your actual Django settings module name
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'lab_guard.settings')

# ✅ Initialize Django
django.setup()

# ✅ Import models after Django setup
from myapp.models import Student, Attendance, Labschedule, Lab, Course
from django.utils import timezone


def get_current_lab_details():
    """Get current lab and schedule details - you may need to customize this"""
    # This is a placeholder - you need to determine which lab the student is in
    # You might get this from the system's location, user input, or default lab

    # For now, let's assume you have a default lab or you can prompt the user
    try:
        # You can modify this logic based on your requirements
        current_lab = Lab.objects.first()  # Get first lab as default
        if not current_lab:
            print("⚠️ No lab configured in the system")
            return None, None

        # Get current day and time
        now = datetime.now()
        current_day = now.strftime('%A')  # Monday, Tuesday, etc.
        current_time = now.time()

        # Find matching lab schedule
        schedule = Labschedule.objects.filter(
            LAB=current_lab,
            day__icontains=current_day,  # Case-insensitive match
            from_hour__lte=current_time,
            to_hour__gte=current_time
        ).first()

        return current_lab, schedule
    except Exception as e:
        print(f"⚠️ Error getting lab details: {e}")
        return None, None


def mark_attendance(student, lab_schedule=None):
    """Mark attendance for a recognized student"""
    try:
        now = datetime.now()
        current_date = now.strftime('%Y-%m-%d')
        current_hour = now.strftime('%H:00')  # Hour in format "14:00"

        # Check if attendance already marked for this student today
        existing_attendance = Attendance.objects.filter(
            STUDENT=student,
            date=current_date
        ).first()

        if existing_attendance:
            print(f"ℹ️ Attendance already marked for {student.name} today at {existing_attendance.hour}")
            return False

        # Create new attendance record
        attendance = Attendance.objects.create(
            date=current_date,
            hour=current_hour,
            Status='Present',  # Note: Your model uses 'Status' with capital S
            STUDENT=student
        )

        print(f"✅ Attendance marked for {student.name} at {current_date} {current_hour}")

        # Optional: You can also log to a separate attendance log file
        with open('attendance_log.txt', 'a') as f:
            f.write(f"{current_date},{current_hour},{student.name},{student.id}\n")

        return True

    except Exception as e:
        print(f"❌ Error marking attendance for {student.name}: {e}")
        return False


def load_known_faces():
    known_encodings = []
    known_names = []
    known_students = []  # Store student objects for attendance marking

    MEDIA_ROOT = r"C:\Users\skagg\PycharmProjects\lab_guard\media"

    print("🔍 Loading student face encodings from database...")

    for student in Student.objects.all():
        try:
            print(f"🧠 {student.name} photo value:", student.photo)

            # ✅ Remove '/media/' prefix if present
            photo_path = student.photo
            if photo_path.startswith("/media/"):
                photo_path = photo_path[len("/media/"):]

            # Combine with MEDIA_ROOT
            photo_path = os.path.join(MEDIA_ROOT, photo_path)

            if os.path.exists(photo_path):
                image = face_recognition.load_image_file(photo_path)
                encodings = face_recognition.face_encodings(image)
                if encodings:
                    known_encodings.append(encodings[0])
                    known_names.append(student.name)
                    known_students.append(student)  # Store the student object
                    print(f"✅ Loaded face for: {student.name}")
                else:
                    print(f"⚠️ No face found in photo for: {student.name}")
            else:
                print(f"⚠️ Photo not found at path: {photo_path}")

        except Exception as e:
            print(f"❌ Error processing {student.name}: {e}")

    print(f"\n✅ Total loaded faces: {len(known_encodings)}")
    return known_encodings, known_names, known_students


def open_camera_and_match_student():
    known_encodings, known_names, known_students = load_known_faces()

    if not known_encodings:
        print("⚠️ No known faces found. Please add student photos first.")
        return

    # Get current lab details
    current_lab, current_schedule = get_current_lab_details()
    if current_lab:
        print(f"🏫 Current Lab: {current_lab.name}")
    if current_schedule:
        print(f"📚 Current Schedule: {current_schedule.SUBJECT.subject} with {current_schedule.TUTOR.name}")

    cap = cv2.VideoCapture(0)
    print("📷 Camera started. Press 'q' to quit.")
    print("📝 Attendance will be marked automatically when students are recognized.")

    recognized_faces = set()  # Track already recognized faces in this session
    attendance_marked_today = set()  # Track students who already have attendance today

    while True:
        ret, frame = cap.read()
        if not ret:
            print("⚠️ Failed to capture frame from camera.")
            break

        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        face_locations = face_recognition.face_locations(rgb_frame)
        face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

        for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):
            distances = face_recognition.face_distance(known_encodings, face_encoding)
            best_match_index = np.argmin(distances) if len(distances) > 0 else None
            name = "Unknown"
            color = (0, 0, 255)  # Default red for unknown

            if best_match_index is not None and distances[best_match_index] < 0.5:
                name = known_names[best_match_index]
                color = (0, 255, 0)  # Green for recognized

                # Get the student object
                student = known_students[best_match_index]

                # Check if we should mark attendance
                current_date = datetime.now().strftime('%Y-%m-%d')

                # Create a unique key for this student today
                student_today_key = f"{student.id}_{current_date}"

                # Mark attendance if not already marked today
                if student_today_key not in attendance_marked_today:
                    if mark_attendance(student, current_schedule):
                        attendance_marked_today.add(student_today_key)
                        # Show success message on frame
                        cv2.putText(frame, "✅ Attendance Marked!", (left, bottom + 25),
                                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

                # Print to terminal only once per session (for recognition)
                if name not in recognized_faces:
                    recognized_faces.add(name)
                    print(f"✅ Face matched: {name}")

                # Display student info on frame
                cv2.putText(frame, f"Student: {name}", (left, top - 35),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

                # Check if attendance was already marked today
                existing = Attendance.objects.filter(STUDENT=student, date=current_date).first()
                if existing:
                    cv2.putText(frame, f"✓ Already marked at {existing.hour}", (left, bottom + 25),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 1)

            else:
                cv2.putText(frame, "Not Recognized", (left, top - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

            # Draw rectangle around face
            cv2.rectangle(frame, (left, top), (right, bottom), color, 2)

        # Add info text at the top of the frame
        now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        cv2.putText(frame, f"Date/Time: {now}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

        if current_lab:
            cv2.putText(frame, f"Lab: {current_lab.name}", (10, 60),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

        cv2.putText(frame, f"Marked today: {len(attendance_marked_today)}", (10, 90),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)

        cv2.imshow("🎓 Student Attendance System", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

    # Print summary
    print("\n📊 Session Summary:")
    print(f"   Total students recognized: {len(recognized_faces)}")
    print(f"   Attendance marked today: {len(attendance_marked_today)}")
    print("👋 Camera closed.")


if __name__ == "__main__":
    open_camera_and_match_student()