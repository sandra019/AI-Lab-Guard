from django.contrib.auth.models import User
from django.db import models
from datetime import date

# Create your models here.
class Department(models.Model):
    dept_name=models.CharField(max_length=100)

class Course(models.Model):
    course_name = models.CharField(max_length=100)
    sem = models.CharField(max_length=100)
    DEPARTMENT = models.ForeignKey(Department, on_delete=models.CASCADE)

class Lab(models.Model):
    name = models.CharField(max_length=100)

class Subject(models.Model):
    subject = models.CharField(max_length=100)
    semester = models.CharField(max_length=100)
    COURSE = models.ForeignKey(Course, on_delete=models.CASCADE)
    # LAB = models.ForeignKey(Lab, on_delete=models.CASCADE)

class Student(models.Model):
    LOGIN=models.OneToOneField(User,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    phone_no=models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    dob = models.CharField(max_length=100)
    gender = models.CharField(max_length=100)
    COURSE = models.ForeignKey(Course, on_delete=models.CASCADE)
    sem = models.CharField(max_length=100)
    photo = models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pin = models.CharField(max_length=100)

class Lab_assi(models.Model):
    LOGIN = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    gender = models.CharField(max_length=100)
    dob = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    phone = models.CharField(max_length=100)
    photo = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pin = models.CharField(max_length=100)

class Tutor(models.Model):
    LOGIN = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    dob = models.CharField(max_length=100)
    photo = models.CharField(max_length=100)
    gender = models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pin = models.CharField(max_length=100)
    DEPARTMENT = models.ForeignKey(Department, on_delete=models.CASCADE)

class Labschedule(models.Model):
    semester = models.CharField(max_length=100)
    day = models.CharField(max_length=100)
    from_hour = models.TimeField()
    to_hour = models.TimeField()
    SUBJECT = models.ForeignKey(Subject, on_delete=models.CASCADE)
    TUTOR = models.ForeignKey(Tutor, on_delete=models.CASCADE)
    LAB = models.ForeignKey(Lab, on_delete=models.CASCADE)
    COURSE = models.ForeignKey(Course, on_delete=models.CASCADE)

# class Report(models.Model):
#     date = models.CharField(max_length=100)
#     time = models.CharField(max_length=100)
#     title = models.CharField(max_length=100)
#     LAB_ASSISTANT = models.ForeignKey(Lab_assi, on_delete=models.CASCADE)

class System(models.Model):
    name = models.CharField(max_length=100)
    macaddress = models.CharField(max_length=100)
    LAB= models.ForeignKey(Lab, on_delete=models.CASCADE)
    LAB_ASSISTANT = models.ForeignKey(Lab_assi, on_delete=models.CASCADE)

# class Newapp(models.Model):
#     appname = models.CharField(max_length=100)
#     status = models.CharField(max_length=100)
#     SYSTEM = models.ForeignKey(System, on_delete=models.CASCADE)

class Allocate(models.Model):
    SUBJECT = models.ForeignKey(Subject, on_delete=models.CASCADE)
    TUTOR = models.ForeignKey(Tutor, on_delete=models.CASCADE)

class Lab_allocate(models.Model):
    LAB = models.ForeignKey(Lab, on_delete=models.CASCADE)
    LAB_ASSISTANT = models.ForeignKey(Lab_assi, on_delete=models.CASCADE)

class System_allocate(models.Model):
    SYSTEM = models.ForeignKey(System, on_delete=models.CASCADE)
    STUDENT = models.ForeignKey(Student, on_delete=models.CASCADE)
    LAB_ASSISTANT = models.ForeignKey(Lab_assi, on_delete=models.CASCADE)
    LAB= models.ForeignKey(Lab, on_delete=models.CASCADE)
    SCHEDULE= models.ForeignKey(Labschedule, on_delete=models.CASCADE)

class File_logs(models.Model):
    filename = models.CharField(max_length=100)
    date = models.CharField(max_length=100)
    time = models.CharField(max_length=100)
    operation = models.CharField(max_length=100)
    SYSTEM = models.ForeignKey(System, on_delete=models.CASCADE)
    STUDENT = models.ForeignKey(Student, on_delete=models.CASCADE)
    risk_score = models.IntegerField(default=0)

class Blockedapp(models.Model):
    appname = models.CharField(max_length=100)

class Feedback(models.Model):
    date = models.CharField(max_length=100)
    feedback = models.CharField(max_length=100)
    STUDENT = models.ForeignKey(Student, on_delete=models.CASCADE)
    TUTOR = models.ForeignKey(Tutor, on_delete=models.CASCADE)


class Complaints(models.Model):
    date = models.CharField(max_length=100)
    complaint = models.CharField(max_length=100)
    reply = models.CharField(max_length=100)
    status = models.CharField(max_length=100)
    STUDENT = models.ForeignKey(Student, on_delete=models.CASCADE)
    TUTOR = models.ForeignKey(Tutor, on_delete=models.CASCADE)


class Attendance(models.Model):
    date = models.DateField(default=date.today)
    time = models.TimeField(auto_now_add=True)
    Status = models.CharField(max_length=100)
    SUBJECT = models.ForeignKey(Subject, on_delete=models.CASCADE, null=True, blank=True)
    STUDENT = models.ForeignKey(Student, on_delete=models.CASCADE)
    COURSE = models.ForeignKey(Course, on_delete=models.CASCADE)
    SCHEDULE= models.ForeignKey(Labschedule, on_delete=models.CASCADE)


# class Health_report(models.Model):
#     problem = models.CharField(max_length=100)
#     solved_status = models.CharField(max_length=100)
#     SYSTEM = models.ForeignKey(System, on_delete=models.CASCADE)


class App_logs(models.Model):
    date = models.CharField(max_length=100)
    time = models.CharField(max_length=100)
    app_name = models.CharField(max_length=100)
    SYSTEM = models.ForeignKey(System, on_delete=models.CASCADE)
    STUDENT = models.ForeignKey(Student, on_delete=models.CASCADE)
    risk_score = models.IntegerField(default=0)


# class Keylogs(models.Model):
#     date = models.CharField(max_length=100)
#     time = models.CharField(max_length=100)
#     log = models.CharField(max_length=100)
#     SYSTEM = models.ForeignKey(System, on_delete=models.CASCADE)
#     STUDENT = models.ForeignKey(Student, on_delete=models.CASCADE)


# class Screenshots(models.Model):
#     date = models.CharField(max_length=100)
#     time = models.CharField(max_length=100)
#     photo = models.CharField(max_length=100)
#     status = models.CharField(max_length=100)
#     SYSTEM = models.ForeignKey(System, on_delete=models.CASCADE)


class Help(models.Model):
    date = models.CharField(max_length=100)
    time = models.CharField(max_length=100)
    Status = models.CharField(max_length=100)
    LAB = models.ForeignKey(Lab, on_delete=models.CASCADE)
    STUDENT = models.ForeignKey(Student, on_delete=models.CASCADE)



