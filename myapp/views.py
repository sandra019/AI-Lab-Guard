import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from itertools import chain
from operator import attrgetter
from random import randint

import face_recognition
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth.models import Group, User
from django.core.files.storage import FileSystemStorage
from django.db.models import Q
from django.http import JsonResponse, HttpResponse
from django.shortcuts import render, redirect
from django.contrib import messages


# Create your views here.
from django.utils.datetime_safe import datetime

from myapp.models import Tutor, Department, Course, Lab, Subject, Student, Lab_assi, System, Allocate, Lab_allocate, \
    System_allocate, Labschedule, Complaints, Feedback, Help


def home(request):
    return render(request,'home.html')




import psutil
import socket
from datetime import datetime



def login_get(request):
    return render(request,'login.html')
# def login_post(request):
#     unme=request.POST['uname']
#     pas=request.POST['paswd']
#     a=authenticate(request,username=unme,password=pas)
#     if a is not None:
#         login(request,a)
#         if a.groups.filter(name="Admin"):
#             return redirect('/myapp/admin_home')
#         elif a.groups.filter(name="Lab_assistant"):
#             return redirect('/myapp/labassist_home')
#         elif a.groups.filter(name="Tutor"):
#             return redirect('/myapp/tutor_home')
#         elif a.groups.filter(name="Student"):
#             return redirect('/myapp/face_check')
#     else:
#         return redirect('/myapp/login_get/')

def login_post(request):
    unme = request.POST['uname']
    pas = request.POST['paswd']
    a = authenticate(request, username=unme, password=pas)

    if a is not None:

        if a.groups.filter(name="Admin").exists():
            login(request, a)
            return redirect('/myapp/admin_home')
        elif a.groups.filter(name="Lab_assistant").exists():
            login(request, a)
            return redirect('/myapp/labassist_home')
        elif a.groups.filter(name="Tutor").exists():
            login(request, a)
            return redirect('/myapp/tutor_home')


        elif a.groups.filter(name="Student").exists():
            try:
                student = Student.objects.get(LOGIN=a)


                current_hostname = socket.gethostname().strip().lower()

                day_today = datetime.now().strftime("%A")
                time_now = datetime.now().time()


                allocation = System_allocate.objects.filter(
                    STUDENT=student,
                    SCHEDULE__day=day_today,
                    SCHEDULE__from_hour__lte=time_now,
                    SCHEDULE__to_hour__gte=time_now
                ).first()

                if allocation:
                    allocated_pc_id = allocation.SYSTEM.macaddress.strip().lower()

                    if allocated_pc_id == current_hostname:
                        login(request, a)
                        return redirect('/myapp/face_check')
                    else:
                        return HttpResponse(
                            f"<script>alert('Wrong System! You are assigned to {allocated_pc_id}. This is {current_hostname}');window.history.back();</script>")
                else:
                    return HttpResponse(
                        "<script>alert('No system allocated for you at this time!');window.history.back();</script>")

            except Student.DoesNotExist:
                return HttpResponse(
                    "<script>alert('Student profile not found.');window.location='/myapp/login_get';</script>")
    else:
        return HttpResponse("<script>alert('Invalid Credentials');window.history.back();</script>")


# def login_post(request):
#     unme = request.POST['uname']
#     pas = request.POST['paswd']
#
#     # User-ne authenticate cheyyunnu
#     a = authenticate(request, username=unme, password=pas)
#
#     if a is not None:
#         login(request, a)
#         # Session-il user id set cheyyunnu (Custom queries-nu vendi)
#         request.session['lid'] = a.id
#
#         if a.groups.filter(name="Admin").exists():
#             return redirect('/myapp/admin_home')
#
#         elif a.groups.filter(name="Lab_assistant").exists():
#             return redirect('/myapp/labassist_home')
#
#         elif a.groups.filter(name="Tutor").exists():
#             return redirect('/myapp/tutor_home')
#
#         elif a.groups.filter(name="Student").exists():
#             # Student-ne direct home-ilekk vidathe face recognition-ilekk vidunnu
#             # Pinne system check venamennu thonnumbol ivide aayirikkum logic add cheyyendath
#             return redirect('/myapp/student_face_attendence')
#
#     else:
#         # Login failed aayal thirich login page-ilekk
#         return redirect('/myapp/login_get/')

def logout_view(request):
    logout(request)
    return redirect('/myapp/login_get/')

# def forgot_password_post(request):
#     email = request.POST.get('email')
#
#     # Check if user exists
#     users = User.objects.filter(username=email)
#     if not users.exists():
#         return render(request,'forgotpassword.html',{'messaage':'email doesnot exist'})
#
#     user = users.first()
#
#
#     # Generate new password
#     new_pass = str(randint(10000, 99999))
#     user.password = make_password(new_pass)
#     user.save()
#     print(new_pass)
#
#     # Send password via email
#     smtp_server = "smtp.gmail.com"
#     smtp_port = 587
#     sender_email = "trainingstarted@gmail.com"
#     app_password = "nlxasujxgazlbmgz"
#     subject = "Your New Password - Meditrust"
#     body = f"Your new password is: {new_pass}"
#
#     message = MIMEMultipart()
#     message["From"] = sender_email
#     message["To"] = email
#     message["Subject"] = subject
#     message.attach(MIMEText(body, "plain"))
#
#     server = smtplib.SMTP(smtp_server, smtp_port)
#     server.starttls()
#     server.login(sender_email, app_password)
#     server.send_message(message)
#     server.quit()
#
#     return redirect('login')
#
# def change_password(request):
#     return render(request, 'changepasswordprovider.html')
#
# def change_password_post(request):
#     Old_Password = request.POST['Old_Password']
#     New_password = request.POST['New_password']
#     Confirm_password = request.POST['Confirm_password']
#     if not request.user.check_password(Old_Password):
#         return render(request, 'changepasswordprovider.html', {'error': 'Current password is incorrect'})
#     if New_password != Confirm_password:
#         return render(request, 'changepasswordprovider.html', {'error': 'New passwords do not match'})
#     request.user.set_password(New_password)
#     request.user.save()
#     return redirect('login')

# ADMIN

def admin_view_profile(request):

    admin_data = request.user
    return render(request, 'Admin/admin_view_profile.html', {'data': admin_data})

from django.shortcuts import render
from .models import App_logs, File_logs

def admin_view_app_logs(request):

    logs = App_logs.objects.all().order_by('-id')[:100]
    return render(request, 'Admin/view_app_logs.html', {'app_logs': logs})

def admin_view_file_logs(request):

    logs = File_logs.objects.all().order_by('-id')[:100]
    return render(request, 'Admin/view_file_logs.html', {'file_logs': logs})



# def admin_home(request):
#     # 1. Existing Counts (User & Dept Management)
#     tutors = Tutor.objects.all().count()
#     assistants = Lab_assi.objects.all().count()
#     students = Student.objects.all().count()
#     labs = Lab.objects.all().count()
#     subjects = Subject.objects.all().count()
#     courses = Course.objects.all().count()
#     departments = Department.objects.all().count()
#
#     # 2. Monitoring Hub Logic (Time-based)
#     day_now = datetime.now().strftime("%A")
#     time_now = datetime.now().strftime("%H:%M")
#
#     # Current Live Session in any lab
#     active_session = Labschedule.objects.filter(
#         day=day_now,
#         from_hour__lte=time_now,
#         to_hour__gte=time_now
#     ).first()
#
#     # If no live session, find the very next one
#     next_session = None
#     if not active_session:
#         next_session = Labschedule.objects.filter(
#             day=day_now,
#             from_hour__gt=time_now
#         ).order_by('from_hour').first()
#
#     display_session = active_session if active_session else next_session
#     is_live = True if active_session else False
#
#     # 3. Hardware & Alert Counts
#     sc = System.objects.all().count() # Total systems across all labs
#     pending_help = Help.objects.filter(Status="Pending").count()
#
#     context = {
#         'tutor_count': tutors,
#         'assistant_count': assistants,
#         'student_count': students,
#         'lab_count': labs,
#         'sub_count': subjects,
#         'course_count': courses,
#         'dept_count': departments,
#         # Hub related data:
#         'display_session': display_session,
#         'is_live': is_live,
#         'system_count': sc,
#         'pending_help': pending_help,
#     }
#
#     return render(request, 'Admin/admin_home.html', context)

from django.shortcuts import render
from .models import *
from datetime import datetime
from itertools import chain
from operator import attrgetter

from datetime import datetime
from itertools import chain
from operator import attrgetter
from django.shortcuts import render
from .models import Labschedule, System, Help, App_logs, File_logs


# def admin_home(request):
#
#     now = datetime.now()
#     day_now = now.strftime("%A")
#     time_now = now.time()
#     date_now = now.date()
#
#
#     active_session = Labschedule.objects.filter(
#         day=day_now,
#         from_hour__lte=time_now,
#         to_hour__gte=time_now
#     ).first()
#
#
#     next_session = None
#     if not active_session:
#         next_session = Labschedule.objects.filter(
#             day=day_now,
#             from_hour__gt=time_now
#         ).order_by('from_hour').first()
#
#
#     display_session = active_session if active_session else next_session
#     is_live = True if active_session else False
#
#
#     combined_logs = []
#
#     if active_session:
#
#         app_critical = App_logs.objects.filter(
#             date=date_now,
#             time__gte=active_session.from_hour,
#             time__lte=active_session.to_hour,
#             risk_score__gte=50
#         ).order_by('-id')
#
#
#         file_critical = File_logs.objects.filter(
#             date=date_now,
#             time__gte=active_session.from_hour,
#             time__lte=active_session.to_hour,
#             risk_score__gte=50
#         ).order_by('-id')
#
#
#         combined_logs = sorted(
#             chain(app_critical, file_critical),
#             key=attrgetter('time'),
#             reverse=True
#         )[:12]
#     # else:
#
#     # 5. Hardware & Alert Counts
#     sc = System.objects.all().count()
#     pending_help = Help.objects.filter(Status="Pending").count()
#
#     context = {
#         'display_session': display_session,
#         'is_live': is_live,
#         'system_count': sc,
#         'pending_help': pending_help,
#         'critical_alerts': combined_logs,
#     }
#
#     return render(request, 'Admin/admin_home.html', context)

from datetime import datetime
from itertools import chain
from operator import attrgetter
from django.shortcuts import render
from .models import Labschedule, App_logs, File_logs, System, Help, Lab

def admin_home(request):

    now = datetime.now()
    day_now = now.strftime("%A")
    time_now = now.time()
    date_now = now.date()


    all_labs = Lab.objects.all()
    lab_status_data = []

    for lab in all_labs:

        current_lab_session = Labschedule.objects.filter(
            LAB=lab,
            day=day_now,
            from_hour__lte=time_now,
            to_hour__gte=time_now
        ).first()

        lab_status_data.append({
            'lab_name': lab.name,
            'is_occupied': True if current_lab_session else False,
            'session': current_lab_session
        })


    active_session = Labschedule.objects.filter(
        day=day_now,
        from_hour__lte=time_now,
        to_hour__gte=time_now
    ).first()


    next_session = None
    if not active_session:
        next_session = Labschedule.objects.filter(
            day=day_now,
            from_hour__gt=time_now
        ).order_by('from_hour').first()

    display_session = active_session if active_session else next_session
    is_live = True if active_session else False


    combined_logs = []
    if active_session:
        app_critical = App_logs.objects.filter(
            date=date_now,
            time__gte=active_session.from_hour,
            time__lte=active_session.to_hour,
            risk_score__gte=50
        ).order_by('-id')

        file_critical = File_logs.objects.filter(
            date=date_now,
            time__gte=active_session.from_hour,
            time__lte=active_session.to_hour,
            risk_score__gte=50
        ).order_by('-id')

        combined_logs = sorted(
            chain(app_critical, file_critical),
            key=attrgetter('time'),
            reverse=True
        )[:12]

    # 6. Hardware & Alert Counts
    sc = System.objects.all().count()
    pending_help = Help.objects.filter(Status="Pending").count()


    context = {
        'display_session': display_session,
        'is_live': is_live,
        'system_count': sc,
        'pending_help': pending_help,
        'critical_alerts': combined_logs,
        'lab_status_data': lab_status_data,
    }

    return render(request, 'Admin/admin_home.html', context)

def admin_change_password(request):
    return render(request, 'Admin/admin_change_password.html')


def admin_change_password_post(request):
    Current_pw = request.POST['current_pw']
    new_pw = request.POST['npw']
    confirm_pw = request.POST['confirm_pw']

    user = request.user

    if not check_password(Current_pw,user.password):
        return redirect('/myapp/admin_change_password')



    # if not u.check_password(Current_pw):
    #     return render(request, 'Admin/admin_changepw.html')
    #
    # if new_pw != confirm_pw:
    #     return render(request, 'Admin/admin_changepw.html')

    user.set_password(new_pw)
    user.save()

    return redirect('/myapp/login_get/')


def admin_add_dept_get(request):
    return render(request, 'Admin/admin_add_dept.html')
def admin_add_dept_post(request):
    dep_nm=request.POST['dept_name']
    dep=Department()
    dep.dept_name=dep_nm
    dep.save()
    return redirect('/myapp/admin_view_dept')

def admin_edit_dept_get(request,id):
    edit_dept=Department.objects.get(id=id)
    return render(request,'Admin/admin_edit_dept.html',{'data':edit_dept})
def admin_edit_dept_post(request):
    id=request.POST['id']
    dep_nm = request.POST['dept_name']

    dep = Department(id=id)
    dep.dept_name = dep_nm
    dep.save()
    return redirect('/myapp/admin_view_dept')

def admin_delete_dept_get(request,id):
    delete_dept=Department.objects.get(id=id).delete()
    return redirect('/myapp/admin_view_dept')


def admin_add_course_get(request):
    s=Department.objects.all()
    return render(request, 'Admin/admin_add_course.html', {"data": s})
def admin_add_course_post(request):
    dep=request.POST['dep']
    crs_nm=request.POST['course_name']
    sem = request.POST['sem']
    cr = Course()
    cr.DEPARTMENT_id=dep
    cr.course_name = crs_nm
    cr.sem= sem
    cr.save()
    return redirect('/myapp/admin_view_course')

def admin_edit_course_get(request,id):
    department=Department.objects.all()
    edit_course=Course.objects.get(id=id)
    return render(request,'Admin/admin_edit_course.html',{'data':edit_course,'d':department})
def admin_edit_course_post(request):
    id = request.POST['id']
    dep = request.POST['dep']
    crs_nm = request.POST['course_name']
    sem = request.POST['sem']

    cr = Course.objects.get(id=id)
    cr.DEPARTMENT = Department.objects.get(id=dep)
    cr.course_name = crs_nm
    cr.sem = sem
    cr.save()
    return redirect('/myapp/admin_view_course')

def admin_delete_course_get(request,id):
    delete_course=Course.objects.get(id=id).delete()
    return redirect('/myapp/admin_view_course')


def admin_add_lab_get(request):
    return render(request, 'Admin/admin_add_lab.html')
def admin_add_lab_post(request):
    lab_nm=request.POST['lab_name']
    lb = Lab()
    lb.name = lab_nm
    lb.save()
    return redirect('/myapp/admin_view_lab')

def admin_edit_lab_get(request,id):
    edit_lab=Lab.objects.get(id=id)
    return render(request,'Admin/admin_edit_lab.html',{'data':edit_lab})
def admin_edit_lab_post(request):
    id=request.POST['id']
    lab_nm = request.POST['lab_name']

    lb = Lab.objects.get(id=id)
    lb.name = lab_nm
    lb.save()
    return redirect('/myapp/admin_view_lab')

def admin_delete_lab_get(request,id):
    delete_lab=Lab.objects.get(id=id).delete()
    return redirect('/myapp/admin_view_lab')


def admin_add_sub_get(request):
    b=Course.objects.all()
    l=Lab.objects.all()
    return render(request, 'Admin/admin_add_sub.html', {"data": b,"dat":l})
def admin_add_sub_post(request):
    cor=request.POST['course_name']
    la=request.POST['lab_name']
    sub_nm=request.POST['sub_name']
    semm = request.POST['sem']
    sb = Subject()
    sb.COURSE_id=cor
    sb.LAB_id=la
    sb.subject = sub_nm
    sb.semester = semm
    sb.save()
    return redirect('/myapp/admin_view_sub')

def admin_edit_sub_get(request,id):
    course=Course.objects.all()
    lab=Lab.objects.all()
    edit_sub=Subject.objects.get(id=id)
    return render(request,'Admin/admin_edit_sub.html',{'data':edit_sub,'d1':course,'d2':lab})
def admin_edit_sub_post(request):
    id = request.POST['id']
    cor = request.POST['course_name']
    la = request.POST['lab_name']
    sub_nm = request.POST['sub_name']
    semm = request.POST['sem']

    sb = Subject.objects.get(id=id)
    sb.COURSE = Course.objects.get(id=cor)
    sb.LAB = Lab.objects.get(id=la)
    sb.subject = sub_nm
    sb.semester = semm
    sb.save()
    return redirect('/myapp/admin_view_sub')

def admin_delete_sub_get(request,id):
    delete_sub=Subject.objects.get(id=id).delete()
    return redirect('/myapp/admin_view_sub')


def admin_add_student_get(request):
    cor=Course.objects.all()
    return render(request, 'Admin/admin_add_student.html',{'data':cor})
def admin_add_student_post(request):
    email = request.POST['email']
    if User.objects.filter(username=email).exists():
        from django.contrib import messages
        messages.error(request, f"Registration Failed: A user with the email {email} already exists!")
        return redirect('/myapp/admin_add_lab_assistants_get')
    name = request.POST['fname']
    phone = request.POST['phone']
    dob= request.POST['dob']
    gender= request.POST['gender']
    cor = request.POST['course_name']
    sem= request.POST['sem']
    place = request.POST['place']
    city= request.POST['city']
    state = request.POST['state']
    pin = request.POST['pincode']
    img = request.FILES['img']
    import random
    password = random.randint(0000, 9999)
    print(password, "password")
    user = User.objects.create(username=email, password=make_password(password))
    user.groups.add(Group.objects.get(name="Student"))
    user.save()

    fs = FileSystemStorage()
    date = datetime.now().strftime("%y%m%d%H%M%S") + ".jpg"
    fs.save(date, img)
    path = fs.url(date)

    st = Student()
    st.LOGIN=user
    st.COURSE_id = cor
    st.name = name
    st.phone_no = phone
    st.email = email
    st.dob = dob
    st.gender= gender
    st.sem=sem
    st.place = place
    st.city=city
    st.state=state
    st.pin = pin
    st.photo = path
    st.save()
    return redirect('/myapp/admin_view_student')

def admin_edit_student_get(request,id):
    course=Course.objects.all()
    edit_stu=Student.objects.get(id=id)
    return render(request,'Admin/admin_edit_student.html',{'data':edit_stu,'d1':course})
def admin_edit_student_post(request):
    id = request.POST['id']
    name = request.POST['fname']
    phone = request.POST['phone']
    # email = request.POST['email']
    dob = request.POST['dob']
    gender = request.POST['gender']
    cor = request.POST['course_name']
    sem = request.POST['sem']
    place = request.POST['place']
    city = request.POST['city']
    state = request.POST['state']
    pin = request.POST['pincode']

    if 'img' in request.FILES:
        img = request.FILES['img']
        fs = FileSystemStorage()
        date = datetime.now().strftime("%y%m%d%H%M%S") + ".jpg"
        fs.save(date, img)
        path = fs.url(date)

        st = Student.objects.get(id=id)
        st.COURSE = Course.objects.get(id=cor)
        st.name = name
        st.phone_no = phone
        # st.email = email
        st.dob = dob
        st.gender= gender
        st.sem=sem
        st.place = place
        st.city=city
        st.state=state
        st.pin = pin
        st.photo = path
        st.save()
        return redirect('/myapp/admin_view_student')

    else:
        st = Student.objects.get(id=id)
        st.COURSE = Course.objects.get(id=cor)
        st.name = name
        st.phone_no = phone
        # st.email = email
        st.dob = dob
        st.gender = gender
        st.sem = sem
        st.place = place
        st.city = city
        st.state = state
        st.pin = pin

        st.save()
        return redirect('/myapp/admin_view_student')

def admin_delete_student_get(request,id):
    delete_stu=Student.objects.get(id=id).delete()
    return redirect('/myapp/admin_view_student')



def admin_add_lab_assistants_get(request):
    return render(request, 'Admin/admin_add_lab_assistants.html')
def admin_add_lab_assistants_post(request):
    email = request.POST['email']
    if User.objects.filter(username=email).exists():
        from django.contrib import messages
        messages.error(request, f"Registration Failed: A user with the email {email} already exists!")
        return redirect('/myapp/admin_add_lab_assistants_get')
    name = request.POST['fname']
    phone = request.POST['phone']
    # email = request.POST['email']
    dob= request.POST['dob']
    gender= request.POST['gender']
    city= request.POST['city']
    state = request.POST['state']
    pin = request.POST['pincode']
    img = request.FILES['img']
    import random
    password = random.randint(0000, 9999)
    print(password, "password")
    user = User.objects.create(username=email, password=make_password(password))
    user.groups.add(Group.objects.get(name="Lab_assistant"))
    user.save()

    fs = FileSystemStorage()
    date = datetime.now().strftime("%y%m%d%H%M%S") + ".jpg"
    fs.save(date, img)
    path = fs.url(date)

    la = Lab_assi()
    la.LOGIN = user
    la.name = name
    la.phone = phone
    la.email = email
    la.dob = dob
    la.gender= gender
    la.city=city
    la.state=state
    la.pin = pin
    la.photo = path
    la.save()
    return redirect('/myapp/admin_view_lab_assistants')


def admin_edit_lab_assistants_get(request,id):
    edit_labassist=Lab_assi.objects.get(id=id)
    return render(request,'Admin/admin_edit_lab_assistant.html',{'data':edit_labassist})
def admin_edit_lab_assistants_post(request):
    id = request.POST['id']
    name = request.POST['fname']
    phone = request.POST['phone']
    # email = request.POST['email']
    dob = request.POST['dob']
    gender = request.POST['gender']
    city = request.POST['city']
    state = request.POST['state']
    pin = request.POST['pincode']

    if 'img' in request.FILES:
        img = request.FILES['img']
        fs = FileSystemStorage()
        date = datetime.now().strftime("%y%m%d%H%M%S") + ".jpg"
        fs.save(date, img)
        path = fs.url(date)

        la = Lab_assi.objects.get(id=id)
        la.name = name
        la.phone = phone
        # la.email = email
        la.dob = dob
        la.gender = gender
        la.city = city
        la.state = state
        la.pin = pin
        la.photo = path
        la.save()
        return redirect('/myapp/admin_view_lab_assistants')

    else:
        la = Lab_assi.objects.get(id=id)
        la.name = name
        la.phone = phone
        # la.email = email
        la.dob = dob
        la.gender = gender
        la.city = city
        la.state = state
        la.pin = pin

        la.save()
        return redirect('/myapp/admin_view_lab_assistants')

def admin_delete_lab_assistants_get(request,id):
    delete_labassist=Lab_assi.objects.get(id=id).delete()
    return redirect('/myapp/admin_view_lab_assistants')





# def admin_delete_lab_assistant(request, id):
#     # 1. Get the profile
#     assistant = LabAssistant.objects.get(id=id)
#
#     # 2. Get the actual User object
#     user_account = assistant.LOGIN
#
#     if user_account:
#         # 3. CRITICAL: Clear all group associations first
#         # This removes the links in auth_user_groups table
#         user_account.groups.clear()
#
#         # 4. Now you can safely delete the user
#         user_account.delete()
#
#     return redirect('/admin_view_lab_assistants')




def admin_add_tutor_get(request):
    dep=Department.objects.all()
    return render(request, 'Admin/admin_add_tutor.html',{'data':dep})
def admin_add_tutor_post(request):
    email = request.POST['em']
    if User.objects.filter(username=email).exists():
        from django.contrib import messages
        messages.error(request, f"Registration Failed: A user with the email {email} already exists!")
        return redirect('/myapp/admin_add_student_get')
    name = request.POST['nm']
    phone = request.POST['phn']
    dob= request.POST['do']
    gender= request.POST['gender']
    dept = request.POST['dept_name']
    place = request.POST['pla']
    city= request.POST['cit']
    state = request.POST['sta']
    pin = request.POST['pin']
    img = request.FILES['img']
    import random
    password = random.randint(0000, 9999)
    print(password, "password")
    user = User.objects.create(username=email, password=make_password(password))
    user.groups.add(Group.objects.get(name="Tutor"))
    user.save()

    fs = FileSystemStorage()
    date = datetime.now().strftime("%y%m%d%H%M%S") + ".jpg"
    fs.save(date, img)
    path = fs.url(date)

    tu = Tutor()
    tu.LOGIN = user
    tu.DEPARTMENT_id = dept
    tu.name = name
    tu.phone = phone
    tu.email = email
    tu.dob = dob
    tu.gender= gender
    tu.place = place
    tu.city=city
    tu.state=state
    tu.pin = pin
    tu.photo = path
    tu.save()
    return redirect('/myapp/admin_view_tutor')

def admin_edit_tutor_get(request,id):
    dept=Department.objects.all()
    edit_tut=Tutor.objects.get(id=id)
    return render(request,'Admin/admin_edit_tutor.html',{'data':edit_tut,'d':dept})
def admin_edit_tutor_post(request):
    id = request.POST['id']
    name = request.POST['nm']
    phone = request.POST['phn']
    # email = request.POST['em']
    dob = request.POST['do']
    gender = request.POST['gender']
    dept = request.POST['dept_name']
    place = request.POST['pla']
    city = request.POST['cit']
    state = request.POST['sta']
    pin = request.POST['pin']

    if 'img' in request.FILES:
        img = request.FILES['img']
        fs = FileSystemStorage()
        date = datetime.now().strftime("%y%m%d%H%M%S") + ".jpg"
        fs.save(date, img)
        path = fs.url(date)


        tu = Tutor.objects.get(id=id)
        tu.DEPARTMENT = Department.objects.get(id=dept)
        tu.name = name
        tu.phone = phone
        # tu.email = email
        tu.dob = dob
        tu.gender = gender
        tu.place = place
        tu.city = city
        tu.state = state
        tu.pin = pin
        tu.photo = path
        tu.save()
        return redirect('/myapp/admin_view_tutor')

    else:
        tu = Tutor.objects.get(id=id)
        tu.name = name
        tu.phone = phone
        # tu.email = email
        tu.dob = dob
        tu.gender = gender
        tu.city = city
        tu.state = state
        tu.pin = pin

        tu.save()
        return redirect('/myapp/admin_view_tutor')

def admin_delete_tutor_get(request,id):
    delete_tut=Tutor.objects.get(id=id).delete()
    return redirect('/myapp/admin_view_tutor')



def admin_view_dept(request):
    dep = Department.objects.all()
    return render(request, 'Admin/admin_view_dept.html', {"data": dep})
def admin_view_course(request):
    co = Course.objects.all()
    return render(request, 'Admin/admin_view_course.html', {"data": co})
def admin_view_lab(request):
    la = Lab.objects.all()
    return render(request, 'Admin/admin_view_lab.html', {"data": la})
def admin_view_sub(request):
    sub = Subject.objects.all()
    return render(request, 'Admin/admin_view_sub.html', {"data": sub})
def admin_view_student(request):
    st = Student.objects.all()
    return render(request, 'Admin/admin_view_student.html', {"data": st})
def admin_view_lab_assistants(request):
    assi = Lab_assi.objects.all()
    return render(request, 'Admin/admin_view_lab_assistants.html', {"data": assi})
def admin_view_tutor(request):
    tu=Tutor.objects.all()
    return render(request, 'Admin/admin_view_tutor.html', {"data":tu})
def admin_view_tutor_per(request):
    per=Feedback.objects.all()
    return render(request, 'Admin/admin_view_tutor_per.html',{"data":per})
def admin_view_system_details(request):
    return render(request, 'Admin/admin_view_system_details.html')
# def admin_view_scheduled_lab(request):
#     sch = Labschedule.objects.all()
#     return render(request, 'Admin/admin_view_scheduled_lab.html',{"data":sch})

# def admin_view_scheduled_lab(request):
#     # User-nu select cheyyaan vendi filters
#     sel_course = request.GET.get('course_name', '')
#     sel_year = request.GET.get('year', '')
#
#     days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
#     time_slots = [
#         "09:00 - 10:00",
#         "10:00 - 11:00",
#         "11:20 - 12:20",
#         "13:20 - 14:20",
#         "14:20 - 15:20",
#         "15:30 - 16:30",
#         "01:30 - 02:30",
#     ]
#
#     # Empty timetable structure
#     timetable = {day: {slot: None for slot in time_slots} for day in days}
#
#     # Filtered schedules mathram edukkunnu
#     schedules = Labschedule.objects.all()
#
#     if sel_course:
#         schedules = schedules.filter(COURSE_id=sel_course)
#
#     # IDs: Year_Map_Logic_ID
#     if sel_year:
#         sem_list = [int(sel_year) * 2 - 1, int(sel_year) * 2]
#         schedules = schedules.filter(semester__in=sem_list)
#
#     for schedule in schedules:
#         # IDs: Slot_Parser_ID
#         # Time format cleaning (Leading zeros and seconds remove cheyyan)
#         f_hr = schedule.from_hour.strftime('%H:%M')
#         t_hr = schedule.to_hour.strftime('%H:%M')
#         slot = f"{f_hr} - {t_hr}"
#
#         if schedule.day in timetable and slot in timetable[schedule.day]:
#             # Semester to Year Mapping
#             sem_int = int(schedule.semester)
#             if sem_int in [1, 2]:
#                 year = "1st Year"
#             elif sem_int in [3, 4]:
#                 year = "2nd Year"
#             elif sem_int in [5, 6]:
#                 year = "3rd Year"
#             elif sem_int in [7, 8]:
#                 year = "4th Year"
#             else:
#                 year = f"Sem {sem_int}"
#
#             schedule.year = year
#             timetable[schedule.day][slot] = schedule
#
#     # IDs: Filter_Context_ID
#     return render(request, 'Admin/admin_view_scheduled_lab.html', {
#         "timetable": timetable,
#         "days": days,
#         "time_slots": time_slots,
#         "courses": Course.objects.all(),  # Filter bar-nu vendi
#         "sel_course": sel_course,
#         "sel_year": sel_year
#     })


from django.shortcuts import render
from .models import Labschedule, Course, Subject, Tutor, Lab


def admin_view_scheduled_lab(request):
    # Filter values from request
    sel_course = request.GET.get('course_name', '')
    sel_year = request.GET.get('year', '')

    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
    time_slots = [
        "09:00 - 10:00",
        "10:00 - 11:00",
        "11:20 - 12:20",
        "13:20 - 14:20",
        "14:20 - 15:20",
        "15:30 - 16:30",
        "12:20 - 13:20",
    ]


    timetable = {day: {slot: [] for slot in time_slots} for day in days}


    schedules = Labschedule.objects.all()

    if sel_course:
        schedules = schedules.filter(COURSE_id=sel_course)

    if sel_year:
        # Year to Semester Mapping (1st Year -> Sem 1,2 etc.)
        sem_list = [int(sel_year) * 2 - 1, int(sel_year) * 2]
        schedules = schedules.filter(semester__in=sem_list)

    for schedule in schedules:
        # Time Formatting (Leading zeros/seconds handle)
        try:
            f_hr = schedule.from_hour.strftime('%H:%M')
            t_hr = schedule.to_hour.strftime('%H:%M')
            slot = f"{f_hr} - {t_hr}"

            if schedule.day in timetable and slot in timetable[schedule.day]:
                # Semester to Year string mapping
                sem_int = int(schedule.semester)
                year_map = {
                    1: "1st Year", 2: "1st Year",
                    3: "2nd Year", 4: "2nd Year",
                    5: "3rd Year", 6: "3rd Year",
                    7: "4th Year", 8: "4th Year"
                }
                schedule.year = year_map.get(sem_int, f"Sem {sem_int}")


                timetable[schedule.day][slot].append(schedule)
        except AttributeError:
            continue

    context = {
        "timetable": timetable,
        "days": days,
        "time_slots": time_slots,
        "courses": Course.objects.all(),
        "sel_course": sel_course,
        "sel_year": sel_year
    }

    return render(request, 'Admin/admin_view_scheduled_lab.html', context)

def admin_view_allocated_labs(request):
    alloclab = Lab_allocate.objects.all()
    return render(request, 'Admin/admin_view_allocated_labs.html',{"data":alloclab})
def admin_view_allocated_sub(request):
    allocsub = Allocate.objects.all()
    return render(request, 'Admin/admin_view_allocated_sub.html',{"data":allocsub})


# def admin_allocate_lab_get(request):
#     lab = Lab.objects.all()
#     lab_assi = Lab_assi.objects.all()
#     return render(request,'Admin/admin_allocate_lab.html',{"data":lab,"dat":lab_assi})
# def admin_allocate_lab_post(request):
#     la = request.POST['lab_name']
#     labassi= request.POST['fname']
#
#     al = Lab_allocate()
#     al.LAB_id = la
#     al.LAB_ASSISTANT_id = labassi
#     al.save()
#     return redirect('/myapp/admin_home')

def admin_allocate_lab_get(request):
    # Lab_allocate table-il ippo ulla ellam allocated lab IDs-um oru list aayi edukkunnu
    # values_list('LAB_id', flat=True) upayogichal IDs mathram kittum
    allocated_lab_ids = Lab_allocate.objects.values_list('LAB_id', flat=True)

    # All labs-il ninnu mukalil kittiya allocated IDs illatha (exclude) baaki labs mathram edukkunnu
    # Ippo assign cheyatha lab-ukal mathrame dropdown-il varu
    available_labs = Lab.objects.exclude(id__in=allocated_lab_ids)

    # Assistant-marude list normal aayi edukkunnu
    lab_assi = Lab_assi.objects.all()

    return render(request, 'Admin/admin_allocate_lab.html', {
        "data": available_labs,
        "dat": lab_assi
    })

def admin_allocate_lab_post(request):
    la = request.POST['lab_name']
    labassi = request.POST['fname']

    # Oru lab-inu oru assistant mathram ennanu ninte requirement enkil
    # already database-il undo ennu check cheyyunnath nallathaanu (Safety-kku vendi)
    if not Lab_allocate.objects.filter(LAB_id=la).exists():
        al = Lab_allocate()
        al.LAB_id = la
        al.LAB_ASSISTANT_id = labassi
        al.save()

    return redirect('/myapp/admin_home')

def admin_assign_sub_get(request):
    courses = Course.objects.all()
    selected_course_id = request.GET.get('course_id')  # URL-il ninnu course_id edukkunnucourses = Course.objects.all()
    subjects = []
    tutors = []
    if selected_course_id:
        # Course-ile subjects filter cheyyunnu
        subjects = Subject.objects.filter(COURSE_id=selected_course_id)

        # Course-nte Department-ile tutors-ne filter cheyyunnu
        course_obj = Course.objects.get(id=selected_course_id)
        tutors = Tutor.objects.filter(DEPARTMENT_id=course_obj.DEPARTMENT_id)

    return render(request, 'Admin/admin_assign_sub.html', {
        "courses": courses,
        "data": subjects,
        "dat": tutors,
        "selected_course": selected_course_id
    })

def admin_assign_sub_post(request):
    su = request.POST['sub_name']
    tu= request.POST['nm']

    assign = Allocate()
    assign.SUBJECT_id = su
    assign.TUTOR_id = tu
    assign.save()
    return redirect('/myapp/admin_home')



# def admin_schedule_lab_get(request):
#     sel_course = request.GET.get('course_name', '')
#     sel_sem = request.GET.get('semester', '')
#
#     crs = Course.objects.all()
#     lb = Lab.objects.all()
#
#     sub = []
#     tut = []
#
#     if sel_course and sel_sem:
#         # 1. Subject-ne filter cheyyunnu
#         sub = Subject.objects.filter(COURSE_id=sel_course, semester=sel_sem)
#
#         # 2. FIX: Subject-il TUTOR illathekond nammal 'Subject' vazhi 'Allocate' table-il ninnu tutor-ne edukkunnu.
#         # Ninte Subject model-il ninnu 'allocate' enna related field vazhi tutor-ne fetch cheyyunnu.
#         # Athava 'Allocate' model direct filter cheyyuka:
#         from .models import Allocate  # Ninte allocation model name enthanonnu check cheyyuka
#         allocations = Allocate.objects.filter(SUBJECT__COURSE_id=sel_course, SUBJECT__semester=sel_sem)
#
#         # Tutor list edukkunnu
#         tut_ids = allocations.values_list('TUTOR_id', flat=True).distinct()
#         tut = Tutor.objects.filter(id__in=tut_ids)
#
#     return render(request, 'Admin/admin_schedule_lab.html', {
#         "data": sub,
#         "tutors": tut,
#         "courses": crs,
#         "labs": lb,
#         "sel_course": sel_course,
#         "sel_sem": sel_sem
#     })
#
#
# def admin_schedule_lab_post(request):
#     day = request.POST['day']
#     fro = request.POST['fr_hr']
#     to = request.POST['to_hr']
#     su = request.POST['sub_name']
#     tu = request.POST['tutor_name']
#     co = request.POST['course_name']
#     sem = request.POST['semester']
#     la = request.POST['lab_name']
#
#     # 1. TIME OVERLAP LOGIC
#     time_overlap = Q(day=day, from_hour__lt=to, to_hour__gt=fro)
#
#     # 2. CHECK FOR CLASHES
#     # Tutor clash
#     if Labschedule.objects.filter(time_overlap, TUTOR_id=tu).exists():
#         messages.error(request, "Tutor is already busy at this time!")
#         return redirect(f'/myapp/admin_schedule_lab_get?course_name={co}&semester={sem}')
#
#     # Lab clash
#     if Labschedule.objects.filter(time_overlap, LAB_id=la).exists():
#         messages.error(request, "Lab is already occupied at this time!")
#         return redirect(f'/myapp/admin_schedule_lab_get?course_name={co}&semester={sem}')
#
#     # Batch clash
#     if Labschedule.objects.filter(time_overlap, COURSE_id=co, semester=sem).exists():
#         messages.error(request, "This Batch already has another lab at this time!")
#         return redirect(f'/myapp/admin_schedule_lab_get?course_name={co}&semester={sem}')
#
#     # 3. SAVE DATA
#     sch = Labschedule()
#     sch.SUBJECT_id = su
#     sch.TUTOR_id = tu
#     sch.COURSE_id = co
#     sch.LAB_id = la
#     sch.semester = sem
#     sch.day = day
#     sch.from_hour = fro
#     sch.to_hour = to
#     sch.save()
#
#     messages.success(request, "Lab Schedule added successfully!")
#     return redirect('/myapp/admin_view_scheduled_lab')


from django.db.models import Q

def admin_schedule_lab_get(request):
    sel_course = request.GET.get('course_name', '')
    sel_year = request.GET.get('year', '') # IDs: Year_Mapping_ID

    crs = Course.objects.all()
    lb = Lab.objects.all()
    sub = []
    tut = []

    if sel_course and sel_year:
        # Year-ine Semester list aayi mapping cheyyunnu
        # Year 1 -> [1,2], Year 2 -> [3,4], Year 3 -> [5,6], Year 4 -> [7,8]
        sem_range = [int(sel_year) * 2 - 1, int(sel_year) * 2]

        # IDs: Filter_Logic_ID
        sub = Subject.objects.filter(COURSE_id=sel_course, semester__in=sem_range)

        allocations = Allocate.objects.filter(
            SUBJECT__COURSE_id=sel_course,
            SUBJECT__semester__in=sem_range
        )

        tut_ids = allocations.values_list('TUTOR_id', flat=True).distinct()
        tut = Tutor.objects.filter(id__in=tut_ids)

    return render(request, 'Admin/admin_schedule_lab.html', {
        "data": sub,
        "tutors": tut,
        "courses": crs,
        "labs": lb,
        "sel_course": sel_course,
        "sel_year": sel_year # Template-il year dropdown set cheyyaan
    })


def admin_schedule_lab_post(request):
    day = request.POST['day']
    fro = request.POST['fr_hr']
    to = request.POST['to_hr']
    su = request.POST['sub_name']
    tu = request.POST['tutor_name']
    co = request.POST['course_name']
    # Year-il ninnu select cheythittulla subject-inte semester edukkunnu
    su_obj = Subject.objects.get(id=su)
    sem = su_obj.semester
    la = request.POST['lab_name']

    # IDs: Schedule_Clash_ID
    time_overlap = Q(day=day, from_hour__lt=to, to_hour__gt=fro)

    # Clash Checks
    if Labschedule.objects.filter(time_overlap, TUTOR_id=tu).exists():
        messages.error(request, "Tutor is already busy!")
        return redirect(f'/myapp/admin_schedule_lab_get?course_name={co}&year={request.POST.get("year", "")}')

    if Labschedule.objects.filter(time_overlap, LAB_id=la).exists():
        messages.error(request, "Lab is already occupied!")
        return redirect(f'/myapp/admin_schedule_lab_get?course_name={co}&year={request.POST.get("year", "")}')

    # IDs: Data_Save_ID
    sch = Labschedule()
    sch.SUBJECT_id = su
    sch.TUTOR_id = tu
    sch.COURSE_id = co
    sch.LAB_id = la
    sch.semester = sem
    sch.day = day
    sch.from_hour = fro
    sch.to_hour = to
    sch.save()

    # messages.success(request, "Lab Schedule added successfully!")
    return redirect('/myapp/admin_view_scheduled_lab')


def bulk_delete_logs(request):
    if request.method == "POST":
        log_ids = request.POST.getlist('log_ids')
        App_logs.objects.filter(id__in=log_ids).delete()
    return redirect('/myapp/view_app_logs')


def bulk_delete_file_logs(request):
    if request.method == "POST":
        file_log_ids = request.POST.getlist('log_ids')
        if file_log_ids:
            File_logs.objects.filter(id__in=file_log_ids).delete()

    return redirect('/myapp/view_file_logs')

# TUTOR

from django.shortcuts import render
from .models import *
from datetime import datetime


def tutor_home(request):

    tutor_obj = Tutor.objects.get(LOGIN=request.user.id)

    # SYSTEM TIME & DAY DATA
    now = datetime.now()
    current_day = now.strftime('%A')  # Innathe divasam (e.g., 'Monday')
    current_time = now.strftime('%H:%M:%S')  # Current clock time

    # FETCH SCHEDULE (Error solved: Using 'day' instead of 'date')
    # Choice-il ulla 'day' field upayogichu query cheyyunnu
    timeline = Labschedule.objects.filter(TUTOR=tutor_obj, day=current_day).order_by('from_hour')

    # STATUS LOGIC
    status = "Idle"
    active_session = None

    for session in timeline:
        # Checking if current time is between from_hour and to_hour
        # Models-il from_hour, to_hour ennanu field names
        if str(session.from_hour) <= current_time <= str(session.to_hour):
            active_session = session
            status = "In-Session"
            break

    context = {
        'data': tutor_obj,
        'status': status,
        'active_session': active_session,
        'timeline': timeline,
    }

    return render(request, 'Tutor/tutor_home.html', context)

def tutor_change_password(request):
    return render(request,'Tutor/tutor_change_password.html')


def tutor_change_password_post(request):
    Current_pw = request.POST['current_pw']
    new_pw = request.POST['npw']
    confirm_pw = request.POST['confirm_pw']

    user = request.user

    if not check_password(Current_pw,user.password):
        return redirect('/myapp/tutor_change_password')

    # if not u.check_password(Current_pw):
    #     return render(request, 'Admin/admin_changepw.html')
    #
    # if new_pw != confirm_pw:
    #     return render(request, 'Admin/admin_changepw.html')

    user.set_password(new_pw)
    user.save()

    return redirect('/myapp/login_get/')

def tutor_edit_profile_get(request,id):
    dept = Department.objects.all()
    edit_profile= Tutor.objects.get(id=id)
    return render(request, 'Tutor/tutor_edit_profile.html', {'data': edit_profile,'d':dept})
def tutor_edit_profile_post(request):
    id = request.POST['id']
    name = request.POST['nm']
    phone = request.POST['phn']
    # email = request.POST['em']
    dob = request.POST['do']
    gender = request.POST['gender']
    dept = request.POST['dept_name']
    place = request.POST['pla']
    city = request.POST['cit']
    state = request.POST['sta']
    pin = request.POST['pin']

    if 'img' in request.FILES:
        img = request.FILES['img']
        fs = FileSystemStorage()
        date = datetime.now().strftime("%y%m%d%H%M%S") + ".jpg"
        fs.save(date, img)
        path = fs.url(date)

        tu = Tutor.objects.get(id=id)
        tu.DEPARTMENT = Department.objects.get(id=dept)
        tu.name = name
        tu.phone = phone
        # tu.email = email
        tu.dob = dob
        tu.gender = gender
        tu.place = place
        tu.city = city
        tu.state = state
        tu.pin = pin
        tu.photo=path
        tu.save()
        return redirect('/myapp/tutor_view_profile')

    else:
        tu = Tutor.objects.get(id=id)
        tu.name = name
        tu.phone = phone
        # tu.email = email
        tu.dob = dob
        tu.gender = gender
        tu.city = city
        tu.state = state
        tu.pin = pin

        tu.save()
        return redirect('/myapp/tutor_view_profile')

def tutor_view_profile(request):
    pro = Tutor.objects.get(LOGIN=request.user.id)
    return render(request, 'Tutor/tutor_view_profile.html', {"data": pro})


def tutor_view_student_list(request):
    # Login cheytha tutor-ude ID session-il ninnu edukunnu

    # Tutor table-il ninnu aa tutorude object edukunnu
    tutor_obj = Tutor.objects.get(LOGIN=request.user.id)

    # Aa tutor-nu allocate cheytha subjects-il ninnu course list matram edukunnu
    # values_list('SUBJECT__COURSE', flat=True) upayogichal course IDs mathram kittum
    assigned_courses = Allocate.objects.filter(TUTOR=tutor_obj).values_list('SUBJECT__COURSE', flat=True).distinct()

    # Student table-il ninnu aa courses-il ulla students-ne mathram filter cheyunnu
    stu = Student.objects.filter(COURSE__in=assigned_courses)

    # Filtered student list page-ilek ayach kodukunnu
    return render(request, 'Tutor/tutor_view_student_list.html', {"data": stu})

def tutor_view_alloc_sub(request):
    alsub = Allocate.objects.filter(TUTOR__LOGIN=request.user.id)
    return render(request,'Tutor/tutor_view_alloc_sub.html',{"data":alsub})

def tutor_view_complaints(request):
    # log_id=request.session.get('id')
    com = Complaints.objects.filter(TUTOR__LOGIN=request.user.id)
    return render(request,'Tutor/tutor_view_complaints.html',{"data":com})

def tutor_send_reply_get(request,id):
    tut = Tutor.objects.all()
    stu = Student.objects.all()
    sen_rep=Complaints.objects.get(id=id)
    return render(request, 'Tutor/tutor_send_replies.html', {"data": tut, "dat": stu,"d":sen_rep})

def tutor_send_reply_post(request):
    id = request.POST['id']
    msg= request.POST['reply']
    # tu = request.POST['nm']
    # st = request.POST['stnm']

    sendd = Complaints.objects.get(id=id)
    # sendd.TUTOR = Tutor.objects.get(id=tu)
    # sendd.STUDENT = Student.objects.get(id=st)
    sendd.reply = msg
    sendd.status = "Replied"
    sendd.save()
    return redirect('/myapp/tutor_view_complaints')




def tutor_delete_complaint_get(request,id):
    delete_com=Complaints.objects.get(id=id).delete()
    return redirect('/myapp/tutor_view_complaints')


from datetime import datetime


def tutor_view_scheduled_lab(request):
    # IDs: Tutor_Course_Fetch_ID
    tutor = Tutor.objects.get(LOGIN_id=request.user.id)

    # Filter params edukkunnu
    sel_subject = request.GET.get('subject_id', '')
    sel_year = request.GET.get('year', '')

    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday","Saturday"]
    time_slots = ["09:00 - 10:00", "10:00 - 11:00", "11:20 - 12:20", "13:20 - 14:20", "14:20 - 15:20","15:30 - 16:30"]

    timetable = {day: {slot: None for slot in time_slots} for day in days}

    # IDs: Subject_Fetch_Logic_ID
    # Tutor class edukkunna unique subjects mathram dropdown-il kaanikkaan
    from .models import Allocate, Subject
    assigned_subjects_ids = Allocate.objects.filter(TUTOR=tutor).values_list('SUBJECT_id', flat=True).distinct()
    my_subjects = Subject.objects.filter(id__in=assigned_subjects_ids)

    # Tutor handle cheyyunna unique course IDs edukkunnu
    my_course_ids = my_subjects.values_list('COURSE_id', flat=True).distinct()

    # IDs: Tutor_Schedule_Filter_ID
    # Default aayi tutor-ude courses-ilulla ELLA schedules-um edukkunnu
    schedules = Labschedule.objects.filter(COURSE_id__in=my_course_ids)

    # Subject filter apply cheyyunnu
    if sel_subject:
        schedules = schedules.filter(SUBJECT_id=sel_subject)

    # Year filter apply cheyyunnu
    if sel_year:
        sem_list = [int(sel_year) * 2 - 1, int(sel_year) * 2]
        schedules = schedules.filter(semester__in=sem_list)

    for schedule in schedules:
        # IDs: Slot_Parser_ID
        f_hr = schedule.from_hour.strftime('%H:%M')
        t_hr = schedule.to_hour.strftime('%H:%M')
        slot = f"{f_hr} - {t_hr}"

        if schedule.day in timetable and slot in timetable[schedule.day]:
            sem_int = int(schedule.semester)
            year_map = {1: "1st Yr", 2: "1st Yr", 3: "2nd Yr", 4: "2nd Yr", 5: "3rd Yr", 6: "3rd Yr", 7: "4th Yr",
                        8: "4th Yr"}
            schedule.year_label = year_map.get(sem_int, f"Sem {sem_int}")

            # Highlight cheyyaan: ee schedule ee tutor-ude swantham aano ennu check cheyyunnu
            schedule.is_mine = (schedule.TUTOR_id == tutor.id)
            timetable[schedule.day][slot] = schedule

    # IDs: Filter_Context_ID
    return render(request, 'Tutor/tutor_view_scheduled_lab.html', {
        "timetable": timetable,
        "days": days,
        "time_slots": time_slots,
        "subjects": my_subjects,
        "sel_subject": sel_subject,
        "sel_year": sel_year,
        "tutor_id": tutor.id
    })


def tutor_view_attendance_history(request):
    try:

        tutor_obj = Tutor.objects.get(LOGIN=request.user.id)

        assigned_course_ids = Allocate.objects.filter(TUTOR=tutor_obj).values_list('SUBJECT__COURSE_id',
                                                                                   flat=True).distinct()

        attendance_data = Attendance.objects.filter(COURSE_id__in=assigned_course_ids).order_by('-date', '-time')

        print(f"Assigned Course IDs for Tutor: {list(assigned_course_ids)}")
        print(f"Total Attendance Records Found: {attendance_data.count()}")

    except Exception as e:
        print(f"Error occurred: {e}")
        attendance_data = []

    return render(request, 'Tutor/tutor_view_attendance.html', {"attendance_data": attendance_data})


# LAB ASSISTANTS

def labassist_home(request):
    # 1. Logged-in Assistant-e edukkaam
    assistant = Lab_assi.objects.get(LOGIN_id=request.user.id)

    # 2. Aa assistant-nu assign cheytha Lab IDs (List aayi)
    my_lab_ids = Lab_allocate.objects.filter(LAB_ASSISTANT=assistant).values_list('LAB_id', flat=True)

    # 3. Time-based logic for Sessions
    day_now = datetime.now().strftime("%A")
    time_now = datetime.now().strftime("%H:%M")

    # Ongoing Session
    current_session = Labschedule.objects.filter(
        LAB_id__in=my_lab_ids,
        day=day_now,
        from_hour__lte=time_now,
        to_hour__gte=time_now
    ).first()

    # Next Session
    next_session = Labschedule.objects.filter(
        LAB_id__in=my_lab_ids,
        day=day_now,
        from_hour__gt=time_now
    ).order_by('from_hour').first()

    # 4. Counts with Filters:
    lc = my_lab_ids.count()  # Lab Count
    sc = System.objects.filter(LAB_id__in=my_lab_ids).count()  # System Count
    ac = System_allocate.objects.filter(LAB_ASSISTANT=assistant).count()  # Total Allocations

    # 5. Alerts Logic
    # Assistant-nu charge ulla lab-ile Pending alerts maathram count cheyyaan
    pending_help_count = Help.objects.filter(Status="Pending", LAB_id__in=my_lab_ids).count()

    # List of alerts for any other use (Recent alerts list)
    alerts = Help.objects.filter(Status="Pending", LAB_id__in=my_lab_ids).order_by('-id')

    context = {
        'system_count': sc,
        'lab_count': lc,
        'allocation_count': ac,
        'pending_help': pending_help_count,  # Ee key aanu HTML-il 'Pending Requests'-nu vendath
        'current': current_session,
        'next': next_session,
        'alerts': alerts,
        'help_count': pending_help_count,
        'lid': assistant
    }
    return render(request, 'Lab_assistant/labassist_home.html', context)


def labassist_change_password(request):
    return render(request, 'Lab_assistant/labassist_change_password.html')

def labassist_change_password_post(request):
    Current_pw = request.POST['current_pw']
    new_pw = request.POST['npw']
    confirm_pw = request.POST['confirm_pw']

    user = request.user

    if not check_password(Current_pw,user.password):
        return redirect('/myapp/labassist_change_password')

    # if not u.check_password(Current_pw):
    #     return render(request, 'Admin/admin_changepw.html')
    #
    # if new_pw != confirm_pw:
    #     return render(request, 'Admin/admin_changepw.html')

    user.set_password(new_pw)
    user.save()

    return redirect('/myapp/login_get/')

def labassist_dashboard(request):
    # Fetch actual counts from your Database Models
    # Example:
    sys_count = System.objects.all().count()

    # 1. Get the assistant profile
    assistant_profile = Lab_assi.objects.get(LOGIN_id=request.user.id)

    # 2. Filter using the object, not the ID string
    labs = Lab_allocate.objects.filter(LAB_ASSISTANT=assistant_profile).count()

    active_allocs = System_allocate.objects.filter(status='Active').count()

    context = {
        'system_count': sys_count,
        'lab_count': labs,
        'allocation_count': active_allocs,
        # ... keep your other context data like user_photo_url ...
    }
    return render(request, 'Lab_assistant/labassist_home.html', context)

# def labassist_add_system_get(request):
#     l = Lab.objects.all()
#     la=Lab_assi.objects.all()
#     return render(request,'Lab_assistant/labassist_add_system.html',{"data": l,"dat":la})


def labassist_add_system_get(request):
    # 1. Get the current Lab Assistant profile
    assistant = Lab_assi.objects.get(LOGIN_id=request.user.id)

    # 2. Find ALL lab allocations for this assistant
    # Using .select_related('LAB') makes the query faster
    allocations = Lab_allocate.objects.filter(LAB_ASSISTANT=assistant).select_related('LAB')

    return render(request, 'Lab_assistant/labassist_add_system.html', {
        "labs": allocations,  # We pass the list of allocations
        "dat": assistant      # Still passing the single assistant object
    })


import re
from django.contrib import messages
def labassist_add_system_post(request):
    lab = request.POST['lab_name']
    labassist = request.POST['fname']
    sys_nam=request.POST['sys_name']
    mac=request.POST['mac']
    mac_regex = r'^([0-9a-fA-F]{2}[:-]){5}([0-9a-fA-F]{2})$'

    if not re.match(mac_regex, mac):
        messages.error(request, "Invalid MAC Address format! Use format like 00:1A:2B:3C:4D:5E")
        return redirect('/myapp/labassist_add_system_get')
    try:
        sy = System()
        # IDs first:
        sy.LAB_id = lab
        sy.LAB_ASSISTANT_id = labassist

        # Other fields:
        sy.name = sys_nam
        sy.macaddress = mac.lower()

        sy.save()
        messages.success(request, "System added successfully!")
    except Exception as e:
        messages.error(request, f"Error saving system: {e}")
        return redirect('/myapp/labassist_add_system_get')


def labassist_delete_system_get(request,id):
    delete_sys=System.objects.get(id=id).delete()
    return redirect('/myapp/labassist_view_system')


# from datetime import datetime
#
#
# def labassist_alloc_systtostu_get(request):
#     # 1. Logged-in assistant
#     labassi = Lab_assi.objects.get(LOGIN_id=request.user.id)
#     my_lab_ids = Lab_allocate.objects.filter(LAB_ASSISTANT=labassi).values_list('LAB_id', flat=True)
#
#     # 2. Innathe divasavum ippozhathe samayavum
#     day_now = datetime.now().strftime("%A")
#     time_now = datetime.now().strftime("%H:%M")  # Format: 13:45 (24hr format)
#
#     # Innu kazhiyatha (to_hour > current_time) schedules mathram edukkaam
#     current_schedules = Labschedule.objects.filter(
#         day=day_now,
#         LAB_id__in=my_lab_ids,
#         to_hour__gt=time_now  # Ending time ippoൾ kazhiyathava
#     )
#
#     # 3. Filtering Logic (Step 1-il schedule select cheythaal)
#     selected_sch_id = request.GET.get('sch_id')
#     available_students = []
#     available_systems = []
#
#     if selected_sch_id:
#         try:
#             sch_obj = Labschedule.objects.get(id=selected_sch_id)
#
#             # Field Name Fix: sem=sch_obj.semester
#             available_students = Student.objects.filter(COURSE=sch_obj.COURSE, sem=sch_obj.semester)
#
#             # Occupied Systems exclude cheyyunnu
#             occupied_pc_ids = System_allocate.objects.filter(SCHEDULE_id=selected_sch_id).values_list('SYSTEM_id',
#                                                                                                       flat=True)
#             available_systems = System.objects.filter(LAB_id=sch_obj.LAB_id).exclude(id__in=occupied_pc_ids)
#         except Labschedule.DoesNotExist:
#             pass
#
#     return render(request, 'Lab_assistant/labassist_alloc_systtostu.html', {
#         "schedules": current_schedules,
#         "dat": available_students,
#         "da": available_systems,
#         "selected_sch": selected_sch_id,
#         "data": [labassi]
#     })
#
#
# def labassist_alloc_systtostu_post(request):
#     la = Lab_assi.objects.get(LOGIN_id=request.user.id)
#     stu_id = request.POST.get('student_id')
#     sys_id = request.POST.get('sys_name')
#     sch_id = request.POST.get('schedule_id')
#
#     # Security: Session kazhinjaal allocate cheyyan pattaruthe
#     try:
#         sch_obj = Labschedule.objects.get(id=sch_id)
#         time_now = datetime.now().strftime("%H:%M")
#
#         if sch_obj.to_hour < time_now:
#             messages.error(request, "This session has already ended!")
#             return redirect('/myapp/labassist_alloc_systtostu_get')
#
#     except Labschedule.DoesNotExist:
#         messages.error(request, "Invalid Schedule.")
#         return redirect('/myapp/labassist_alloc_systtostu_get')
#
#     # Duplicate Allocation Check
#     if System_allocate.objects.filter(SYSTEM_id=sys_id, SCHEDULE_id=sch_id).exists():
#         messages.error(request, "This system is already occupied in this session.")
#         return redirect(f'/myapp/labassist_alloc_systtostu_get?sch_id={sch_id}')
#
#     try:
#         system_obj = System.objects.get(id=sys_id)
#
#         allo = System_allocate()
#         allo.LAB_ASSISTANT = la
#         allo.STUDENT_id = stu_id
#         allo.SYSTEM_id = sys_id
#         allo.LAB_id = system_obj.LAB_id
#         allo.SCHEDULE_id = sch_id
#         allo.save()
#
#         messages.success(request, f"System {system_obj.name} allocated!")
#     except Exception as e:
#         messages.error(request, f"Error: {e}")
#
#     return redirect('/myapp/labassist_home')

from datetime import datetime
from django.db.models import Q

from datetime import datetime


def labassist_alloc_systtostu_get(request):
    labassi = Lab_assi.objects.get(LOGIN_id=request.user.id)
    my_lab_ids = Lab_allocate.objects.filter(LAB_ASSISTANT=labassi).values_list('LAB_id', flat=True)

    day_now = datetime.now().strftime("%A")
    # IDs: Time_Fix_Logic_ID
    # Ippozeathe samayam oru proper time object aayi edukku
    time_now = datetime.now().time()

    # IDs: Q_Filter_Fix_ID
    # Database-il direct compare cheyyumpoൾ Django backend ithu handle cheythu kollum
    current_schedules = Labschedule.objects.filter(
        day=day_now,
        LAB_id__in=my_lab_ids,
        to_hour__gt=time_now  # Time object compare cheyyunnu
    )

    selected_sch_id = request.GET.get('sch_id')
    available_students = []
    available_systems = []

    if selected_sch_id:
        try:
            sch_obj = Labschedule.objects.get(id=selected_sch_id)

            allocated_student_ids = System_allocate.objects.filter(
                SCHEDULE_id=selected_sch_id
            ).values_list('STUDENT_id', flat=True)

            available_students = Student.objects.filter(
                COURSE=sch_obj.COURSE,
                sem=sch_obj.semester
            ).exclude(id__in=allocated_student_ids)

            occupied_pc_ids = System_allocate.objects.filter(
                SCHEDULE_id=selected_sch_id
            ).values_list('SYSTEM_id', flat=True)

            available_systems = System.objects.filter(
                LAB_id=sch_obj.LAB_id
            ).exclude(id__in=occupied_pc_ids)

        except Labschedule.DoesNotExist:
            pass

    return render(request, 'Lab_assistant/labassist_alloc_systtostu.html', {
        "schedules": current_schedules,
        "dat": available_students,
        "da": available_systems,
        "selected_sch": selected_sch_id,
        "data": [labassi]
    })


def labassist_alloc_systtostu_post(request):
    la = Lab_assi.objects.get(LOGIN_id=request.user.id)
    stu_id = request.POST.get('student_id')
    sys_id = request.POST.get('sys_name')
    sch_id = request.POST.get('schedule_id')

    try:
        sch_obj = Labschedule.objects.get(id=sch_id)
        # IDs: Session_Check_ID
        time_now = datetime.now().time()

        # sch_obj.to_hour oru datetime.time object aanu. So string comparison maatti.
        if sch_obj.to_hour < time_now:
            messages.error(request, "This session has already ended!")
            return redirect('/myapp/labassist_alloc_systtostu_get')

    except Labschedule.DoesNotExist:
        messages.error(request, "Invalid Schedule.")
        return redirect('/myapp/labassist_alloc_systtostu_get')

    # Student Duplicate Allocation Check
    if System_allocate.objects.filter(STUDENT_id=stu_id, SCHEDULE_id=sch_id).exists():
        messages.error(request, "This student is already assigned to a system!")
        return redirect(f'/myapp/labassist_alloc_systtostu_get?sch_id={sch_id}')

    # System check
    if System_allocate.objects.filter(SYSTEM_id=sys_id, SCHEDULE_id=sch_id).exists():
        messages.error(request, "This system is already occupied.")
        return redirect(f'/myapp/labassist_alloc_systtostu_get?sch_id={sch_id}')

    try:
        system_obj = System.objects.get(id=sys_id)
        allo = System_allocate()
        allo.LAB_ASSISTANT = la
        allo.STUDENT_id = stu_id
        allo.SYSTEM_id = sys_id
        allo.LAB_id = system_obj.LAB_id
        allo.SCHEDULE_id = sch_id
        allo.save()

        messages.success(request, f"System {system_obj.name} allocated!")
    except Exception as e:
        messages.error(request, f"Error: {e}")

    return redirect('/myapp/labassist_home')

def labassist_edit_profile_get(request,id):
    edit_profile= Lab_assi.objects.get(id=id)
    return render(request, 'Lab_assistant/labassist_edit_profile.html', {'data': edit_profile})


def labassist_edit_profile_post(request):
    id = request.POST['id']
    name = request.POST['fname']
    phone = request.POST['phone']
    # email = request.POST['email']
    dob = request.POST['dob']
    gender = request.POST['gender']
    city = request.POST['city']
    state = request.POST['state']
    pin = request.POST['pincode']



    if 'img' in request.FILES:
        img = request.FILES['img']
        fs = FileSystemStorage()
        date = datetime.now().strftime("%y%m%d%H%M%S") + ".jpg"
        fs.save(date, img)
        path = fs.url(date)

        la = Lab_assi.objects.get(id=id)
        la.name = name
        la.phone = phone
        # la.email = email
        la.dob = dob
        la.gender = gender
        la.city = city
        la.state = state
        la.pin = pin
        la.photo=path
        la.save()
        return redirect('/myapp/labassist_view_profile')

    else:
        la = Lab_assi.objects.get(id=id)
        la.name = name
        la.phone = phone
        # la.email = email
        la.dob = dob
        la.gender = gender
        la.city = city
        la.state = state
        la.pin = pin

        la.save()
        return redirect('/myapp/labassist_view_profile')



def labassist_view_profile(request):
    pro = Lab_assi.objects.get(LOGIN=request.user.id)
    return render(request, 'Lab_assistant/labassist_view_profile.html', {"data": pro})

def labassist_view_stu_list(request):
    stu=Student.objects.all()
    return render(request,'Lab_assistant/labassist_view_stu_list.html',{"data":stu})

def labassist_view_alloc_labs(request):
    o=Lab_allocate.objects.filter(LAB_ASSISTANT__LOGIN_id=request.user)
    print(o)
    return render(request,'Lab_assistant/labassist_view_alloc_labs.html',{'data':o})

def labassist_view_system(request):
    assistant = Lab_assi.objects.get(LOGIN_id=request.user.id)
    # 2. Get all Lab IDs assigned to this assistant from the Labschedule
    # We use .distinct() to avoid duplicate Lab IDs
    assigned_lab_ids = Lab_allocate.objects.filter(LAB_ASSISTANT_id=assistant).values_list('LAB_id', flat=True).distinct()

    # 3. Filter systems that belong to these assigned labs
    if assigned_lab_ids:
        sys = System.objects.filter(LAB_id__in=assigned_lab_ids)
    else:
        # If the assistant has no schedules, return an empty list
        sys = System.objects.none()
    return render(request, 'Lab_assistant/labassist_view_system.html',{"data": sys})


def labassist_view_scheduled_lab(request):
    # IDs: Allocation_Lookup_ID
    # Logged-in Assistant-re edukkunnu
    assistant = Lab_assi.objects.get(LOGIN_id=request.user.id)

    sel_lab = request.GET.get('lab_id', '')
    sel_year = request.GET.get('year', '')

    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    time_slots = ["09:00 - 10:00", "10:00 - 11:00", "11:20 - 12:20", "13:20 - 14:20", "14:20 - 15:20","15:30 - 16:30","01:30 - 02:30"]

    timetable = {day: {slot: None for slot in time_slots} for day in days}

    # Assistant-inu allocate cheytha labs kandupidikkaan (Allocation table vazhi)

    assigned_lab_ids = Lab_allocate.objects.filter(LAB_ASSISTANT=assistant).values_list('LAB_id', flat=True).distinct()

    # Dropdown-il ee assistant-te assigned labs mathram kaanikkan
    my_labs = Lab.objects.filter(id__in=assigned_lab_ids)

    # IDs: Assigned_Schedules_ID
    # Default aayi ee assistant-te assigned labs-ile schedules mathram edukku
    schedules = Labschedule.objects.filter(LAB_id__in=assigned_lab_ids)

    # Dropdown-il ninnu specific lab select cheythaal
    if sel_lab:
        schedules = schedules.filter(LAB_id=sel_lab)

    if sel_year:
        sem_list = [int(sel_year) * 2 - 1, int(sel_year) * 2]
        schedules = schedules.filter(semester__in=sem_list)

    # IDs: Slot_Parser_ID
    for schedule in schedules:
        f_hr = schedule.from_hour.strftime('%H:%M')
        t_hr = schedule.to_hour.strftime('%H:%M')
        slot = f"{f_hr} - {t_hr}"

        if schedule.day in timetable and slot in timetable[schedule.day]:
            sem_int = int(schedule.semester)
            year_map = {1: "1st Yr", 2: "1st Yr", 3: "2nd Yr", 4: "2nd Yr", 5: "3rd Yr", 6: "3rd Yr", 7: "4th Yr",
                        8: "4th Yr"}
            schedule.year_label = year_map.get(sem_int, f"Sem {sem_int}")
            timetable[schedule.day][slot] = schedule

    # IDs: Assistant_Context_ID
    return render(request, 'Lab_assistant/labassist_view_scheduled_lab.html', {
        "timetable": timetable,
        "days": days,
        "time_slots": time_slots,
        "labs": my_labs,
        "sel_lab": sel_lab,
        "sel_year": sel_year,
        "assistant_name": assistant.name
    })

def labassist_view_allocated_sys(request):
    # 1. Login cheythirikkunna Assistant-ne login_id upayogichu edukkaam
    # (Request user id session-il undo ennu check cheyyunnu)
    assistant = Lab_assi.objects.get(LOGIN_id=request.user.id)

    # 2. Ee assistant-nu assign cheytha Lab IDs edukkaam
    # 'Lab_allocate' model-il aanu assistant-um lab-um thammil ulla link ennu karuthunnu
    my_lab_ids = Lab_allocate.objects.filter(LAB_ASSISTANT=assistant).values_list('LAB_id', flat=True)

    # 3. Aa lab-ukalil allocate cheythittulla systems maathram filter cheyyunnu
    # System_allocate -> System -> Lab (ee chain filter cheyyunnu)
    allocsys = System_allocate.objects.filter(SYSTEM__LAB_id__in=my_lab_ids).order_by('-id')

    return render(request, 'Lab_assistant/labassist_view_allocated_sys.html', {"data": allocsys})


from datetime import datetime


def labassist_view_help(request):
    # IDs: Current_Day_ID
    assistant = Lab_assi.objects.get(LOGIN_id=request.user.id)
    my_lab_ids = Lab_allocate.objects.filter(LAB_ASSISTANT=assistant).values_list('LAB_id', flat=True)

    # Innathe divasam (e.g., 'Monday')
    today = datetime.now().strftime("%A")

    # 1. Pending alerts filter cheyyunnu
    alerts = Help.objects.filter(Status="Pending", LAB_id__in=my_lab_ids).order_by('-id')

    # IDs: Allocation_Query_ID
    for i in alerts:
        # filter upyogikkunnathaanu 'get'inekkaal nallathu (Multiple records vannal crash aavilla)
        allocation = System_allocate.objects.filter(
            STUDENT=i.STUDENT,
            LAB=i.LAB,
            SCHEDULE__day__iexact=today  # Case sensitivity ozhivakkan iexact upyogikkaam
        ).first()  # Ettavum recent allocation edukkunnu

        # IDs: Alert_Enrichment_ID
        if allocation and allocation.SYSTEM:
            i.pc_name = allocation.SYSTEM.name
        else:
            # Oru pakshe Schedule Day match aayilla enkil, student-te ettavum vasululla allocation edukkunnu
            fallback_alloc = System_allocate.objects.filter(
                STUDENT=i.STUDENT,
                LAB=i.LAB
            ).order_by('-id').first()

            if fallback_alloc:
                i.pc_name = f"{fallback_alloc.SYSTEM.name} (Last Alloc)"
            else:
                i.pc_name = "Unknown PC"

    help_count = alerts.count()

    return render(request, 'Lab_assistant/labassist_view_help.html', {
        'alerts': alerts,
        'help_count': help_count,
        'lid': assistant
    })



def labassist_resolve_help(request, help_id):
    # 1. Retrieve the Help ID first
    try:
        # Fetch the specific help record
        h = Help.objects.get(id=help_id)

        # 2. Update the status to 'Resolved'
        h.Status = "Resolved"
        h.save()

        # messages.success(request, f"Assistance for {h.STUDENT.name} marked as Resolved.")
    except Help.DoesNotExist:
        messages.error(request, "Error: Alert not found.")

    # 3. Redirect back to the assistant home page
    return redirect('/myapp/labassist_view_help')


def labassist_view_app_logs(request):
    asst_id = Lab_assi.objects.get(LOGIN_id=request.user.id)
    my_labs = System_allocate.objects.filter(LAB_ASSISTANT_id=asst_id).values_list('LAB', flat=True).distinct()

    app_logs = App_logs.objects.filter(SYSTEM__LAB__id__in=my_labs).order_by('-id')

    return render(request, 'Lab_assistant/labassist_view_app_logs.html', {'app_logs': app_logs})



def labassist_view_file_logs(request):
    asst_id = Lab_assi.objects.get(LOGIN_id=request.user.id)

    my_labs = System_allocate.objects.filter(LAB_ASSISTANT_id=asst_id).values_list('LAB', flat=True).distinct()

    file_logs = File_logs.objects.filter(SYSTEM__LAB__id__in=my_labs).order_by('-id')

    return render(request, 'Lab_assistant/labassist_view_file_logs.html', {'file_logs': file_logs})


from django.shortcuts import redirect
from .models import File_logs


def delete_file_logs(request):
    if request.method == "POST":
        log_ids = request.POST.getlist('log_ids')

        if log_ids:
            File_logs.objects.filter(id__in=log_ids).delete()

    return redirect('/myapp/labassist_view_file_logs')


def delete_app_logs(request):
    if request.method == "POST":
        log_ids = request.POST.getlist('log_ids')

        if log_ids:
            App_logs.objects.filter(id__in=log_ids).delete()

    return redirect('/myapp/labassist_view_app_logs')



# from django.utils import timezone
#
#
# def check_restricted_alerts(request):
#     asst_id = Lab_assi.objects.get(LOGIN_id=request.user.id)
#
#
#     restricted_apps = ['Facebook', 'Instagram', 'AnyDesk']
#
#     new_alerts = App_logs.objects.filter(
#         SYSTEM__LAB__system_allocate__LAB_ASSISTANT_id=asst_id,
#         app_name__in=restricted_apps,
#         date=timezone.now().date()
#     ).order_by('-id')[:1]
#
#     if new_alerts.exists():
#         log = new_alerts[0]
#         return JsonResponse({
#             'status': 'alert',
#             'student': log.STUDENT.name,
#             'app': log.app_name,
#             'system': log.SYSTEM.macaddress
#         })
#
#     return JsonResponse({'status': 'safe'})


# STUDENT

def student_home(request):
    # 1. Logged-in Student-e edukkaam
    student = Student.objects.get(LOGIN_id=request.user.id)

    # 2. Aa student-nu ippoൾ allocate cheytha system fetch cheyyunnu
    # filter() + last() upayogichaal ettavum puthiya allocation kittum
    current_allocation = System_allocate.objects.filter(STUDENT=student).last()

    return render(request, 'Student/student_home.html', {
        'allocation': current_allocation,
        'student': student
    })

def student_change_password(request):
    return render(request, 'Student/student_change_password.html')

def student_change_password_post(request):
    Current_pw = request.POST['current_pw']
    new_pw = request.POST['npw']
    confirm_pw = request.POST['confirm_pw']

    user = request.user

    if not check_password(Current_pw,user.password):
        return redirect('/myapp/student_change_password')

    # if not u.check_password(Current_pw):
    #     return render(request, 'Admin/admin_changepw.html')
    #
    # if new_pw != confirm_pw:
    #     return render(request, 'Admin/admin_changepw.html')

    user.set_password(new_pw)
    user.save()

    return redirect('/myapp/login_get/')

def student_edit_profile_get(request,id):
    course = Course.objects.all()
    edit_stu = Student.objects.get(id=id)
    return render(request, 'Student/student_edit_profile.html', {'data': edit_stu, 'd1': course})
def student_edit_profile_post(request):
    id = request.POST['id']
    name = request.POST['fname']
    phone = request.POST['phone']
    # email = request.POST['email']
    dob = request.POST['dob']
    gender = request.POST['gender']
    cor = request.POST['course_name']
    sem = request.POST['sem']
    place = request.POST['place']
    city = request.POST['city']
    state = request.POST['state']
    pin = request.POST['pincode']

    if 'img' in request.FILES:
        img = request.FILES['img']
        fs = FileSystemStorage()
        date = datetime.now().strftime("%y%m%d%H%M%S") + ".jpg"
        fs.save(date, img)
        path = fs.url(date)

        st = Student.objects.get(id=id)
        st.COURSE = Course.objects.get(id=cor)
        st.name = name
        st.phone_no = phone
        # st.email = email
        st.dob = dob
        st.gender = gender
        st.sem = sem
        st.place = place
        st.city = city
        st.state = state
        st.pin = pin
        st.photo = path
        st.save()
        return redirect('/myapp/student_view_profile')

    else:
        st = Student.objects.get(id=id)
        st.COURSE = Course.objects.get(id=cor)
        st.name = name
        st.phone_no = phone
        # st.email = email
        st.dob = dob
        st.gender = gender
        st.sem = sem
        st.place = place
        st.city = city
        st.state = state
        st.pin = pin

        st.save()
        return redirect('/myapp/student_view_profile')

def student_view_profile(request):
    pro = Student.objects.get(LOGIN=request.user.id)
    return render(request, 'Student/student_view_profile.html', {"data": pro})

# def student_view_system_info(request):
#     sys = System_allocate.objects.all()
#     return render(request, 'Student/student_view_system_info.html',{"data": sys})


def student_view_system_info(request):
    # 1. Get the student profile linked to the logged-in user
    # We use LOGIN_id because that matches your Lab_assi logic
    try:
        current_student = Student.objects.get(LOGIN_id=request.user.id)

        # 2. FILTER: Only get rows belonging to this student
        sys = System_allocate.objects.filter(STUDENT=current_student)
    except Student.DoesNotExist:
        # If no student profile is found, return an empty list
        sys = []
    return render(request, 'Student/student_view_system_info.html',{"data": sys})


# def student_send_complaints_get(request):
#     tut = Tutor.objects.all()
#     stu= Student.objects.all()
#     return render(request, 'Student/student_send_complaints.html',{"data": tut,"dat":stu})
#
# def student_send_complaints_post(request):
#     dat=request.POST['date']
#     com=request.POST['complaint']
#
#     tu=request.POST['nm']
#     student_obj = Student.objects.get(LOGIN=request.user.id)
#
#     sendd= Complaints()
#     sendd.TUTOR_id= tu
#     sendd.STUDENT = student_obj
#     sendd.date= dat
#     sendd.complaint=com
#     sendd.save()
#     return redirect('/myapp/student_home')

def student_send_complaints_get(request):
    # Login cheytha kuttiyude ID session-il ninnu edukunu

    # Aa ID vechu student-inte full details (Course adakkam) edukunnu
    student_obj = Student.objects.get(LOGIN=request.user.id)

    # Student-inte course-ile subjects edukuna tutors-ne mathram filter cheyunnu
    # 'Allocate' table-il ninnu venam idu edukkan. Duplicate varathirikaan distinct() upayogikunu
    tutors = Allocate.objects.filter(SUBJECT__COURSE=student_obj.COURSE).values('TUTOR__id', 'TUTOR__name').distinct()

    # Filter cheytha tutor list mathram page-ilek ayach kodukunu
    return render(request, 'Student/student_send_complaints.html', {"data": tutors})


def student_send_complaints_post(request):
    # Form-il ninnu date, complaint, pinne select cheytha tutor-id edukunu
    dat = request.POST['date']
    com = request.POST['complaint']
    tu_id = request.POST['nm']

    # Login cheytha kuttiyude ID vechu student object edukunnu

    student_obj = Student.objects.get(LOGIN=request.user.id)

    # Complaints table-ilek puthiya entry save cheyunnu
    sendd = Complaints()
    sendd.TUTOR_id = tu_id  # Select cheytha tutorude ID
    sendd.STUDENT = student_obj
    sendd.date = dat
    sendd.complaint = com
    sendd.save()

    # Home page-ilek thirich vidunnu
    return redirect('/myapp/student_home')


def student_view_replies(request):
    rep = Complaints.objects.filter(STUDENT__LOGIN=request.user.id)
    return render(request, 'Student/student_view_replies.html',{"data": rep})


def student_send_feedbacks_get(request):
    # Login cheytha kuttiyude ID session-il ninnu edukunu

    # Student-inte course eth aanennu Student table-il ninnu nokkunnu
    student_obj = Student.objects.get(LOGIN=request.user.id)

    # Aa course-ile subjects edukuna tutors-ne mathram Allocate table-il ninnu filter cheyunnu
    # Distinct upayogikunath tutorude peru duplicate avathirikaan aanu
    tutors = Allocate.objects.filter(SUBJECT__COURSE=student_obj.COURSE).values('TUTOR__id', 'TUTOR__name').distinct()

    # Filtered tutors-ne mathram page-ilek ayach kodukunu
    return render(request, 'Student/student_send_feedbacks.html', {"data": tutors})


def student_send_feedbacks_post(request):
    # Form-il ninnu feedback details edukunu
    dat = request.POST['date']
    feed = request.POST['feedback']
    tu_id = request.POST['tnm']  # Tutor ID

    # Session-il ulla ID vechu student object edukunnu
    st_obj = Student.objects.get(LOGIN=request.user.id)

    # Feedback table-ilek puthiya entry save cheyunnu
    ffee = Feedback()
    ffee.TUTOR_id = tu_id
    ffee.STUDENT = st_obj
    ffee.date = dat
    ffee.feedback = feed
    ffee.save()

    # Home page-ilek redirect cheyunnu
    return redirect('/myapp/student_home')


# def student_view_assigned_subject(request):
#     sub = Allocate.objects.all()
#     return render(request, 'Student/student_view_assigned_subject.html',{"data": sub})


def student_view_assigned_subject(request):

    student_obj = Student.objects.get(LOGIN=request.user.id)
    student_course = student_obj.COURSE

    sub = Allocate.objects.filter(SUBJECT__COURSE=student_course)

    return render(request, 'Student/student_view_assigned_subject.html', {"data": sub})


def student_send_help_get(request):

    try:
        # Fetch student object
        student_inst = Student.objects.get(LOGIN=request.user.id)

        # Retrieve the Lab ID from the student's current allocation
        # We look for the active allocation to know which lab to alert
        allocation = System_allocate.objects.filter(STUDENT=student_inst).last()

        if allocation:
            lab_inst = allocation.LAB

            # Create temporal data
            current_date = datetime.now().strftime("%Y-%m-%d")
            current_time = datetime.now().strftime("%I:%M %p")

            # Save the Help Signal (No query box needed)
            h = Help(
                date=current_date,
                time=current_time,
                Status="Pending",
                LAB=lab_inst,
                STUDENT=student_inst
            )
            h.save()

            messages.success(request, f"Help signal sent to Assistant in {lab_inst.name}!")
        else:
            messages.error(request, "Help signal failed: No active lab allocation found.")

    except Exception as e:
        messages.error(request, f"System Error: {str(e)}")

    return redirect('/myapp/student_home')

def student_view_assigned_lab(request):
    try:
        # 1. Get the Student profile linked to the logged-in user
        # This matches the logic of your previous views (e.g., using LOGIN_id)
        current_student = Student.objects.get(LOGIN_id=request.user.id)

        # 2. Filter: Only get allocations belonging to this student
        # .select_related pulls the Lab and System info to avoid extra DB hits
        lab_allocations = System_allocate.objects.filter(STUDENT=current_student).select_related('LAB', 'SYSTEM')

    except Student.DoesNotExist:
        # If the logged-in user isn't a student, return an empty list
        lab_allocations = []

    return render(request, 'Student/student_view_assigned_lab.html', {"data": lab_allocations})


from datetime import datetime


def student_view_lab_schedules(request):
    # Login cheytha student-re details edukkunnu
    student = Student.objects.get(LOGIN_id=request.user.id)

    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    time_slots = ["09:00 - 10:00", "10:00 - 11:00", "11:20 - 12:20", "13:20 - 14:20", "14:20 - 15:20","15:30 - 16:30","01:30 - 02:30"]



    # Timetable structure thayaaraakkunnu
    timetable = {day: {slot: None for slot in time_slots} for day in days}

    # Student-re batch-inu mathramulla schedules filter cheyyunnu
    schedules = Labschedule.objects.filter(
        COURSE=student.COURSE,
        semester=student.sem
    )

    for schedule in schedules:
        f_hr = schedule.from_hour.strftime('%H:%M')
        t_hr = schedule.to_hour.strftime('%H:%M')
        slot = f"{f_hr} - {t_hr}"

        if schedule.day in timetable and slot in timetable[schedule.day]:
            # Semester to Year logic (Optional: template-il year kaanikkanamengil)
            sem_int = int(schedule.semester)
            year_map = {1: "1st Year", 2: "1st Year", 3: "2nd Year", 4: "2nd Year", 5: "3rd Year", 6: "3rd Year",
                        7: "4th Year", 8: "4th Year"}
            schedule.year_label = year_map.get(sem_int, f"Sem {sem_int}")

            timetable[schedule.day][slot] = schedule

    return render(request, 'Student/student_view_lab_schedule.html', {
        "timetable": timetable,
        "days": days,
        "time_slots": time_slots,
        "student": student
    })



#     # Face verification
#     photo_path = os.path.join(settings.MEDIA_ROOT, str(student.photo))
#     result = verify_face(photo_path)
#
#     if result:
#         # Saving attendance with ID fields prioritized
#         Attendance.objects.create(
#             STUDENT_id=student.id,
#             SUBJECT_id=subject.id,
#             SCHEDULE_id=schedule.id,
#             COURSE_id=student.COURSE.id,
#             date=today_date,
#             Status="Present"
#         )
#
#         return HttpResponse("<script>alert('Attendance Marked');window.location='/myapp/student_home';</script>")
#
#     else:
#         return HttpResponse("<script>alert('Face not recognized');window.history.back();</script>")


import os
from datetime import datetime
from django.conf import settings
from django.http import HttpResponse
from django.shortcuts import redirect
from .models import Student, Attendance, Labschedule, Subject
from .face_verify import verify_face
import subprocess


def face_check(request):
    try:
        student = Student.objects.get(LOGIN=request.user)
    except Student.DoesNotExist:
        return HttpResponse("<script>alert('Student profile not found');window.location='/myapp/login_get';</script>")

    now = datetime.now()
    today_date = now.date()
    current_day = now.strftime("%A")
    current_time = now.time()

    # 2. ഷെഡ്യൂൾ ലോജിക്
    schedule = Labschedule.objects.filter(
        day=current_day,
        from_hour__lte=current_time,
        to_hour__gte=current_time
    ).first()

    if schedule:
        subject = schedule.SUBJECT
        active_schedule_id = schedule.id
    else:
        return HttpResponse(
            "<script>alert('No class scheduled right now');window.location='/myapp/login_get';</script>")

        # --- Duplicate attendance check ---

    already = Attendance.objects.filter(
        STUDENT_id=student.id,
        SUBJECT_id=subject.id,
        SCHEDULE_id=active_schedule_id,
        date=today_date
    )

    if already.exists():
        return HttpResponse(
            "<script>alert('Attendance already marked for this schedule');window.location='/myapp/student_home';</script>")

    photo_str = str(student.photo)
    if photo_str.startswith('/media/'):
        photo_str = photo_str.replace('/media/', '', 1)

    photo_path = os.path.normpath(os.path.join(settings.MEDIA_ROOT, photo_str))

    if not os.path.exists(photo_path):
        return HttpResponse(f"<script>alert('Photo not found at: {photo_path}');window.history.back();</script>")

    result = verify_face(photo_path)

    if result:
        Attendance.objects.create(
            STUDENT_id=student.id,
            SUBJECT_id=subject.id,
            SCHEDULE_id=active_schedule_id,
            COURSE_id=student.COURSE.id,
            date=today_date,
            Status="Present"
        )

        try:

            monitor_script = os.path.join(settings.BASE_DIR, 'myapp', 'student_monitor.py')

            print(f"DEBUG: Looking for script at: {monitor_script}")

            if os.path.exists(monitor_script):
                import sys
                subprocess.Popen([sys.executable, monitor_script])
                print("Monitoring script triggered successfully.")
            else:
                print(f"ERROR: student_monitor.py NOT FOUND at {monitor_script}")

        except Exception as e:
            print(f"Error starting monitoring script: {e}")

        return HttpResponse(
            "<script>alert('Attendance Marked! Monitoring started.');window.location='/myapp/student_home';</script>")
    else:
        return HttpResponse("<script>alert('Face not recognized! Please try again.');window.history.back();</script>")


def student_view_attendance_history(request):
    student = Student.objects.get(LOGIN=request.user)
    history = Attendance.objects.filter(STUDENT=student).order_by('-date', '-time')
    return render(request, 'Student/student_view_attendance_history.html', {'history': history})


# class Systemallocation(object):
#     pass
#
#
# def face_reco(request):
#     from datetime import datetime, time
#     # path = r"C:\Users\amaya\Desktop\labmon-assabah\untitled\untitled\media\22-29-2025-16-29-49.jpg"
#     # mac="50-5A-65-B8-F5-81"
#     photo = request.FILES['photo']
#
#     mac = request.POST['mac']
#     print(mac,"maccc")
#     fs = FileSystemStorage()
#     date = datetime.now().strftime("%Y%m%d-%H%M%S") + 'face.jpg'
#     filename = fs.save(date, photo)
#     path = fs.path(filename)  # ✅ absolute filesystem path
#     print("📸 Uploaded image path:", path)
#
#     aa=System_allocate.objects.filter(SYSTEM__macaddress=mac)
#     aa2=System_allocate.objects.filter(SYSTEM__macaddress=mac)
#
#     # res = Student.objects.all()
#
#     known_encodings = []
#     known_ids = []
#     known_names = []
#
#     for i in aa:
#         try:
#             # Get student photo path
#             s = str(i.STUDENT.photo)
#             s = s.replace("/media/", "")
#             student_path = os.path.join(
#                 "C:\\Users\\skagg\\PycharmProjects\\lab_guard\\media", s
#             )
#             print("🧠 Processing known face:", student_path)
#
#             if os.path.exists(student_path):
#                 picture_of_me = face_recognition.load_image_file(student_path)
#                 encodings = face_recognition.face_encodings(picture_of_me)
#                 if encodings:
#                     known_encodings.append(encodings[0])
#                     known_ids.append(i.STUDENT.id)
#                     known_names.append(i.STUDENT.name)
#                     print(f"✅ Loaded face for {i.STUDENT.name}")
#                 else:
#                     print(f"⚠️ No face found in image for {i.STUDENT.name}")
#             else:
#                 print("⚠️ Missing file:", student_path)
#
#         except Exception as e:
#             print("Error loading image:", e)
#             continue
#
#     # -------------------------------
#     # 3️⃣ Load the uploaded image
#     # -------------------------------
#     print("🔍 Checking uploaded image...")
#     picture_of_others = face_recognition.load_image_file(path)
#     others_face_encodings = face_recognition.face_encodings(picture_of_others)
#     print("Total faces detected in uploaded image:", len(others_face_encodings))
#
#     if not others_face_encodings:
#         return HttpResponse("No faces detected in uploaded image")
#
#     # -------------------------------
#     # 4️⃣ Compare faces
#     # -------------------------------
#     matches_found = False
#     match_id="no"
#     for i, uploaded_face_encoding in enumerate(others_face_encodings):
#         print(f"🧩 Comparing face {i+1}...")
#         results = face_recognition.compare_faces(known_encodings, uploaded_face_encoding, tolerance=0.45)
#         print("Compare result:", results)
#
#         for j, match in enumerate(results):
#             if match:
#                 matches_found = True
#                 match_id=known_ids[j]
#                 print("🎯 Match found for Student ID:", known_ids[j], "Name:", known_names[j])
#
#                 now = datetime.now()
#                 current_time = now.time()
#
#
#                 aa=Attendance()
#
#
#                 # Get current time once
#                 current_time = datetime.now().time()
#
#                 if time(9, 0) <= current_time <= time(10, 0):
#                     aa.hour = 1
#                 elif time(10, 1) <= current_time <= time(11, 0):
#                     aa.hour = 2
#                 elif time(11, 1) <= current_time <= time(12, 0):
#                     aa.hour = 3
#                 elif time(13, 0) <= current_time <= time(14, 0):  # 1 PM - 2 PM
#                     aa.hour = 4
#                 elif time(16, 1) <= current_time <= time(17, 0):  # 4:01 PM - 5 PM
#                     aa.hour = 5
#                 else:
#                     aa.hour = None
#                 aa.status='present'
#                 aa.hour=''
#                 aa.STUDENT_id=match_id
#                 aa.SYSTEM_id=aa2[0].SYSTEM.id
#                 aa.save()
#                 # return JsonResponse({'status':'ok'})
#                 # return HttpResponse(f"Match found: {known_names[j]} (ID: {known_ids[j]})")
#                 break
#
#         if match_id !="no":
#             break
#
#     # if not matches_found:
#     #     print("❌ No match found for uploaded photo.")
#     #     return HttpResponse("No match found")
#
#
#     if match_id !="no":
#             return JsonResponse({'status': 'ok','id': str(match_id)  })
#     else:
#         return JsonResponse({'status': 'no'})
#
#
# def window_get_problems(request):
#     mac=request.POST["mac"]
#     id= request.POST["id"]
#     print(id)
#
#     from  datetime import datetime
#     date = datetime.now().date()
#     dd = Help.objects.filter(date=date, STUDENT_id=id)
#     l = []
#     for i in dd:
#         l.append({
#             'id': i.id,
#             'status': i.status,
#             'time': i.time
#         })
#     print(l)
#     return JsonResponse({'data': l})
#
#
#
# def window_get_blockapps(request):
#     data=Blockedapp.objects.all()
#     l=[]
#     for i in data:
#         l.append({'appname':i.appname})
#     return JsonResponse({'data':l})
#
#
#
#
# def window_get_newapps(request):
#     mac=request.POST['mac']
#     print(mac,"new appps")
#     sys = System.objects.filter(macaddress=mac)
#
#     if sys.exists():
#         s = sys[0].id
#
#         print("aaaaaaaaaaaaaaaaaa")
#         data=Command.objects.filter(SYSTEM_id=s,status='pending').order_by('id')
#
#
#         print(data,"bbbbbbbbbbbbbbbb")
#
#         if data.exists():
#
#             print("ccccccccccccccccccccccccccccccccccccc")
#             id=data[0].id
#
#             appname=Command.objects.get(id=id).command
#             Command.objects.filter(id=id).update(status='done')
#             return JsonResponse({'status':'ok','appname':appname})
#         else:
#             return JsonResponse({'status':'no'})
#
# def window_ins_applogs(request):
#     app=request.POST['app']
#     mac=request.POST['mac']
#
#
#     sys=System.objects.filter(macaddress=mac)
#
#     if sys.exists():
#         sys=sys[0]
#
#
#         sys_all=System_allocate.objects.filter(SYSTEM_id=sys.id)
#         if sys_all.exists():
#
#
#             d=App_logs()
#             d.date = datetime.now().today()
#             d.time = datetime.now().time()
#             d.app_name=app
#             d.SYSTEM_id = sys.id
#             d.STUDENT_id=sys_all[0].STUDENT.id
#             d.save()
#
#             return JsonResponse({"status": 'ok'})
#         else:
#             return JsonResponse({'status': 'no'})
#
#
# def window_ins_filelogs(request):
#     filename=request.POST['filename']
#     operation=request.POST['operation']
#     mac=request.POST['mac']
#
#     sys = System.objects.filter(macaddress=mac)
#
#     if sys.exists():
#         sys=sys[0]
#
#
#         sys_all=Systemallocation.objects.filter(SYSTEM_id=sys.id)
#         if sys_all.exists():
#
#             d=File_logs()
#             d.date = datetime.datetime.now().today()
#             d.time = datetime.datetime.now().time()
#             d.filename=filename
#             d.operation=operation
#             d.SYSTEM_id=sys.id
#             d.STUDENT_id = sys_all[0].STUDENT.id
#             d.save()
#             return JsonResponse({"status": 'ok'})
#         else:
#             return JsonResponse({'status': 'no'})
#
#
#





# from django.http import JsonResponse
# from django.views.decorators.csrf import csrf_exempt
# import json
# from datetime import datetime
# from .models import System, App_logs, File_logs, System_allocate

# @csrf_exempt
# def log_activity_api(request):
#     if request.method == 'POST':
#         try:
#             data = json.loads(request.body)
#             received_id = data.get('mac', '').strip()
#             apps = data.get('apps', [])
#             files = data.get('files', [])
#
#             # സ്ക്രിപ്റ്റിൽ നിന്ന് വരുന്ന ഓപ്പറേഷൻ എടുക്കുന്നു (CREATED/DELETED/OPENED)
#             # ഒന്നും വന്നില്ലെങ്കിൽ ഡിഫോൾട്ട് ആയി 'OPENED' നൽകുന്നു
#             current_op = data.get('operation', 'OPENED')
#
#             # 1. ഹോസ്റ്റ്നെയിം വെച്ച് സിസ്റ്റത്തെ കണ്ടെത്തുന്നു
#             system = System.objects.filter(macaddress__iexact=received_id).first()
#
#             if not system:
#                 print(f"DEBUG: Unknown System! Hostname: {received_id}")
#                 return JsonResponse({'status': 'error', 'message': 'System not registered'})
#
#             now = datetime.now()
#             # 2. അലോക്കേഷൻ കണ്ടെത്തുന്നു
#             allocation = System_allocate.objects.filter(
#                 SYSTEM=system,
#                 SCHEDULE__day=now.strftime("%A"),
#                 SCHEDULE__from_hour__lte=now.time(),
#                 SCHEDULE__to_hour__gte=now.time()
#             ).first()
#
#             if not allocation:
#                 return JsonResponse({'status': 'error', 'message': 'No active allocation'})
#
#             # --- APP LOGS SAVING ---
#             IMPORTANT_APPS = ['pycharm', 'chrome', 'msedge', 'code', 'python', 'winword', 'excel', 'notepad', 'cmd']
#             for app_name in apps:
#                 if any(imp in app_name.lower() for imp in IMPORTANT_APPS):
#                     # ആപ്പുകൾ ഒരു ദിവസം ഒരു തവണ മാത്രം സേവ് ചെയ്താൽ മതി
#                     if not App_logs.objects.filter(STUDENT=allocation.STUDENT, app_name=app_name,
#                                                    date=now.date()).exists():
#                         App_logs.objects.create(
#                             SYSTEM=system,
#                             STUDENT=allocation.STUDENT,
#                             app_name=app_name,
#                             date=now.date(),
#                             time=now.strftime("%H:%M:%S")
#                         )
#
#             # --- FILE LOGS SAVING ---
#             for filename in files:
#                 # ഓരോ ആക്ഷനും (Created, Deleted) പ്രത്യേകം സേവ് ചെയ്യുന്നു.
#                 # അതുകൊണ്ട് ഇവിടെ 'exists()' ചെക്കിംഗ് ഒഴിവാക്കി.
#                 File_logs.objects.create(
#                     SYSTEM=system,
#                     STUDENT=allocation.STUDENT,
#                     filename=filename,
#                     operation=current_op,  # സ്ക്രിപ്റ്റിൽ നിന്നുള്ള ഓപ്പറേഷൻ ഇവിടെ സേവ് ചെയ്യുന്നു
#                     date=now.date(),
#                     time=now.strftime("%H:%M:%S")
#                 )
#
#             print(f"DEBUG: {current_op} logged for {filename if files else 'Apps'} on {received_id}")
#             return JsonResponse({'status': 'success'})
#
#         except Exception as e:
#             print(f"DEBUG ERROR: {str(e)}")
#             return JsonResponse({'status': 'error', 'message': str(e)})
#
#     return JsonResponse({'status': 'invalid method'})

# from django.http import JsonResponse
# from django.views.decorators.csrf import csrf_exempt
# import json
# from datetime import datetime
# from .models import System, App_logs, File_logs, System_allocate, Blockedapp
#
#
# # --- 1. APP RISK AI ANALYZER ---
# def get_app_risk_score(app_name):
#     risk_score = 0
#     app_lower = app_name.lower()
#
#     # Kooduthal risk ulla keywords
#     danger_keywords = ['vnc', 'remote', 'bypass', 'hack', 'torrent', 'vpn', 'game', 'cmd', 'powershell']
#     medium_risk = ['chrome', 'msedge', 'browser', 'anydesk']
#
#     if any(word in app_lower for word in danger_keywords):
#         risk_score = 90
#     elif any(word in app_lower for word in medium_risk):
#         risk_score = 40
#     else:
#         risk_score = 10
#     return risk_score
#
#
# # --- 2. FILE RISK AI ANALYZER ---
# def get_file_risk_score(filename, operation):
#     risk_score = 0
#     file_lower = filename.lower()
#
#     # Apakadakaramaaya file extensions (.exe, .bat etc)
#     danger_exts = ['.exe', '.bat', '.sh', '.cmd', '.js', '.vbs']
#     if any(file_lower.endswith(ext) for ext in danger_exts):
#         risk_score += 50
#
#     # System files-il mattam varuthan sramichal
#     system_keywords = ['config', 'system', 'password', 'registry', 'boot']
#     if any(key in file_lower for key in system_keywords):
#         risk_score += 40
#
#     if operation == "DELETED":
#         risk_score += 10
#
#     return min(risk_score, 100)
#
#
# @csrf_exempt
# def log_activity_api(request):
#     if request.method == 'POST':
#         try:
#             data = json.loads(request.body)
#             received_id = data.get('mac', '').strip()
#             apps = data.get('apps', [])
#             files = data.get('files', [])
#             current_op = data.get('operation', 'OPENED')
#
#             # System-the kandethunnu
#             system = System.objects.filter(macaddress__iexact=received_id).first()
#             if not system:
#                 return JsonResponse({'status': 'error', 'message': 'System not registered'})
#
#             now = datetime.now()
#
#             # Active Allocation (Kutty-ye) kandethunnu
#             allocation = System_allocate.objects.filter(
#                 SYSTEM=system,
#                 SCHEDULE__day=now.strftime("%A"),
#                 SCHEDULE__from_hour__lte=now.time(),
#                 SCHEDULE__to_hour__gte=now.time()
#             ).first()
#
#             if not allocation:
#                 return JsonResponse({'status': 'error', 'message': 'No active allocation'})
#
#             # --- APP LOGGING WITH AI ---
#             for app_name in apps:
#                 a_risk = get_app_risk_score(app_name)
#
#                 # Oru divasam oru app-inu oru log mathram
#                 if not App_logs.objects.filter(STUDENT=allocation.STUDENT, app_name=app_name, date=now.date()).exists():
#                     App_logs.objects.create(
#                         SYSTEM=system,
#                         STUDENT=allocation.STUDENT,
#                         app_name=app_name,
#                         date=now.date(),
#                         time=now.strftime("%H:%M:%S"),
#                         risk_score=a_risk  # AI score save cheyyunnu
#                     )
#
#
#             for filename in files:
#
#                 existing_log = File_logs.objects.filter(
#                     STUDENT=allocation.STUDENT,
#                     filename=filename,
#                     date=now.date()
#                 ).order_by('-id').first()
#
#
#                 if existing_log and (datetime.combine(now.date(), now.time()) - datetime.combine(existing_log.date,
#                                                                                                  existing_log.time)).seconds < 5:
#                     existing_log.operation = "UPDATED/SAVED"
#                     existing_log.time = now.strftime("%H:%M:%S")
#                     existing_log.save()
#                 else:
#                     f_risk = get_file_risk_score(filename, current_op)
#                     File_logs.objects.create(
#                         SYSTEM=system,
#                         STUDENT=allocation.STUDENT,
#                         filename=filename,
#                         operation=current_op,
#                         date=now.date(),
#                         time=now.strftime("%H:%M:%S"),
#                         risk_score=f_risk
#                     )
#
#             return JsonResponse({'status': 'success'})
#
#         except Exception as e:
#             return JsonResponse({'status': 'error', 'message': str(e)})
#
#     return JsonResponse({'status': 'invalid method'})


from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from datetime import datetime, timedelta
from .models import System, App_logs, File_logs, System_allocate, Blockedapp


# --- 1. APP RISK AI ANALYZER ---
def get_app_risk_score(app_name, operation):
    if operation == "RESTRICTED_ACCESS":
        return 100

    risk_score = 0
    app_lower = app_name.lower()

    restricted_keywords = [
        'vlc', 'cmd', 'spotify', 'discord', 'telegram',
        'chrome', 'msedge', 'brave', 'netflix', 'powershell'
    ]

    danger_keywords = ['vnc', 'remote', 'bypass', 'hack', 'torrent', 'vpn', 'game']

    if any(word in app_lower for word in restricted_keywords):
        risk_score = 100
    elif any(word in app_lower for word in danger_keywords):
        risk_score = 90
    else:
        risk_score = 10

    return risk_score


# --- 2. FILE RISK AI ANALYZER ---
def get_file_risk_score(filename, operation):
    risk_score = 0
    file_lower = filename.lower()
    danger_exts = ['.exe', '.bat', '.sh', '.cmd', '.js', '.vbs']
    if any(file_lower.endswith(ext) for ext in danger_exts):
        risk_score += 50
    system_keywords = ['config', 'system', 'password', 'registry', 'boot']
    if any(key in file_lower for key in system_keywords):
        risk_score += 40
    if operation == "DELETED":
        risk_score += 10
    return min(risk_score, 100)


@csrf_exempt
def log_activity_api(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            received_id = data.get('mac', '').strip()
            apps = data.get('apps', [])
            files = data.get('files', [])
            current_op = data.get('operation', 'OPENED')

            system = System.objects.filter(macaddress__iexact=received_id).first()
            if not system:
                return JsonResponse({'status': 'error', 'message': 'System not registered'})

            now = datetime.now()

            allocation = System_allocate.objects.filter(
                SYSTEM=system,
                SCHEDULE__day=now.strftime("%A"),
                SCHEDULE__from_hour__lte=now.time(),
                SCHEDULE__to_hour__gte=now.time()
            ).first()

            if not allocation:
                return JsonResponse({'status': 'session_expired',
                    'action': 'TERMINATE_SCRIPT',
                    'message': 'Monitoring stopped as schedule ended.'})

            # --- APP LOGGING WITH RESTRICTED CHECK ---
            for app_name in apps:
                a_risk = get_app_risk_score(app_name, current_op)

                existing_log = App_logs.objects.filter(STUDENT=allocation.STUDENT, app_name=app_name,
                                                       date=now.date()).exists()

                if current_op == "RESTRICTED_ACCESS" or not existing_log:
                    App_logs.objects.create(
                        SYSTEM=system,
                        STUDENT=allocation.STUDENT,
                        app_name=app_name,
                        date=now.date(),
                        time=now.strftime("%H:%M:%S"),
                        risk_score=a_risk
                    )

            # --- FILE LOGGING  ---
            for filename in files:
                existing_log = File_logs.objects.filter(
                    STUDENT=allocation.STUDENT,
                    filename=filename,
                    date=now.date()
                ).order_by('-id').first()

                if existing_log:
                    # Time difference check
                    log_datetime = datetime.combine(existing_log.date, existing_log.time)
                    if (now - log_datetime).total_seconds() < 5:
                        existing_log.operation = "UPDATED/SAVED"
                        existing_log.time = now.time()
                        existing_log.save()
                        continue

                f_risk = get_file_risk_score(filename, current_op)
                File_logs.objects.create(
                    SYSTEM=system,
                    STUDENT=allocation.STUDENT,
                    filename=filename,
                    operation=current_op,
                    date=now.date(),
                    time=now.strftime("%H:%M:%S"),
                    risk_score=f_risk
                )

            return JsonResponse({'status': 'success'})

        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)})

    return JsonResponse({'status': 'invalid method'})


