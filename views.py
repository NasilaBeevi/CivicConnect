from datetime import datetime

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.hashers import check_password
from django.http import JsonResponse
from django.shortcuts import render,redirect
from django.contrib.auth.models import User,Group


# Create your views here.
from myapp.models import *


def login_get(request):
    return render(request,'login (3).html')

def logout_get(request):
    logout(request)
    return render(request,'login (3).html')


def login_post(request):
    username=request.POST['username']
    password=request.POST['password']

    user=authenticate(request,username=username,password=password)
    if user is not None:
        if user.groups.filter(name="Admin").exists():
            login(request,user)
            return redirect('/myapp/admin_home/')
        elif user.groups.filter(name="Officer").exists():
            login(request,user)
            return redirect('/myapp/officer_home/')
        elif user.groups.filter(name="Billingstaff").exists():
            login(request,user)
            return redirect('/myapp/billingstaff_home/')
        elif user.groups.filter(name="Akshaya").exists():
            login(request,user)
            return redirect('/myapp/akshaya_home/')
        else:
            messages.warning(request,"invalid username or password")
            return redirect('/myapp/login_get/')
    else:
        return render(request,"login (3).html")




def admin_home(request):
    return render(request,'admin home.html')

def admin_add_dept(request):
    return render(request,'admin/AdminAddDept.html')
def admin_add_dept_post(request):
    department=request.POST['dept']
    details=request.POST['details']

    a=DepartmentTable()
    a.DepartmentName=department
    a.Details=details
    a.save()

    return redirect('/myapp/admin_view_dept/#about')





def admin_add_ert(request):
    return render(request,'admin/AdminAddERT.html')
def admin_add_ert_post(request):

    name=request.POST['name']
    photo=request.FILES['photo']
    phone=request.POST['phone']
    email=request.POST['email']
    place=request.POST['place']
    pincode=request.POST['pincode']
    district=request.POST['district']
    username=request.POST['username']
    password=request.POST['password']

    user=User.objects.create_user(username=username,password=password)
    user.save()
    user.groups.add(Group.objects.get(name="EmergencyRescueTeam"))

    b=ERTtable()
    b.name=name
    b.Photo=photo
    b.PhoneNumber=phone
    b.email=email
    b.place=place
    b.pincode=pincode
    b.district=district
    b.LOGIN=user
    b.save()
    return redirect('/myapp/admin_view_emergency/#about')





def admin_add_officer(request):
    d=DepartmentTable.objects.all()
    return render(request,'admin/AdminAddOfficer.html',{"data":d})

def admin_add_officer_post(request):
    name=request.POST['name']
    email = request.POST['email']
    phone = request.POST['phone']
    dob = request.POST['dob']
    gender=request.POST['gender']
    photo=request.FILES['photo']
    place = request.POST['place']
    pincode=request.POST['pincode']
    district=request.POST['district']
    username=request.POST['username']
    password=request.POST['password']
    department=request.POST['department']


    user = User.objects.create_user(username=username, password=password)
    user.save()
    user.groups.add(Group.objects.get(name="Officer"))

    c=OfficerTable()
    c.name=name
    c.email=email
    c.PhoneNumber=phone
    c.DOB=dob
    c.gender=gender
    c.photo=photo
    c.place=place
    c.pincode=pincode
    c.district=district
    c.username=username
    c.password=password
    c.LOGIN = user
    c.DEPARTMENT_id=department
    c.save()
    return redirect('/myapp/admin_view_officer/#about')


def admin_change_password(request):
    return render(request,'admin/AdminChangePwd.html')
def admin_change_password_post(request):
    current_password = request.POST['current password']
    new_password = request.POST['new password']
    confirm_password = request.POST['confirm password']

    f=check_password(current_password,request.user.password)
    if f:
        if new_password == confirm_password:
            user = request.user
            user.set_password(confirm_password)
            user.save()
            messages.success(request,"password changed successfully.Please log in again.")
            return redirect('/myapp/login_get/')
        else:
            messages.error(request,"new password and confirm password do not match.")
            return redirect('/myapp/change_password_get/')
    else:
        messages.error(request, "current password is incorrect.")
        return redirect('/myapp/change_password_get/')



def admin_edit_dept(request,id):
    request.session['id']=id
    a=DepartmentTable.objects.get(id=id)
    return render(request,'admin/AdminEditDept.html',{"data":a})

def admin_edit_dept_post(request):
    dept=request.POST['dept']
    details=request.POST['details']

    b=DepartmentTable.objects.get(id=request.session['id'])
    b.DepartmentName=dept
    b.Details=details
    b.save()
    return redirect('/myapp/admin_view_dept/#about')


def admin_edit_ert(request,id):
    request.session['id'] = id
    a = ERTtable.objects.get(id=id)
    return render(request,'admin/AdminEditERT.html',{"data":a})

def admin_edit_ert_post(request):
    name = request.POST['name']
    PhoneNumber = request.POST['phone']
    email = request.POST['email']
    place = request.POST['place']
    pincode = request.POST['pincode']
    district = request.POST['district']

    a = ERTtable.objects.get(id=request.session['id'])
    a.name = name
    if 'photo' in request.FILES and request.FILES['photo']:
        a.Photo = request.FILES['photo']

    a.PhoneNumber = PhoneNumber
    a.email = email
    a.place = place
    a.pincode = pincode
    a.district = district

    a.save()
    return redirect('/myapp/admin_view_emergency/#about')

def delete_ert(request,id):
    a=ERTtable.objects.get(id=id)
    a.delete()
    return redirect('/myapp/admin_view_emergency/#about')

def admin_edit_officer(request,id):
    request.session['id'] = id
    a = OfficerTable.objects.get(id=id)
    b=DepartmentTable.objects.all()
    return render(request, 'admin/AdminEditOfficer.html', {"data": a,"data2":b})

def admin_edit_officer_post(request):
    name=request.POST['name']
    email = request.POST['email']
    PhoneNumber = request.POST['phone']
    DOB = request.POST['dob']
    gender=request.POST['gender']
    place = request.POST['place']
    pincode=request.POST['pincode']
    district=request.POST['district']
    department=request.POST['department']
    a = OfficerTable.objects.get(id=request.session['id'])
    a.name=name
    a.email=email
    a.PhoneNumber=PhoneNumber
    a.DOB=DOB
    a.gender=gender
    a.DEPARTMENT_id=department

    if 'photo' in request.FILES and request.FILES['photo']:
        a.photo = request.FILES['photo']
    a.place=place
    a.pincode=pincode
    a.district=district
    a.save()
    return redirect('/myapp/admin_view_officer/#about')

def delete_officer(request,id):
    a=OfficerTable.objects.get(id=id)
    a.delete()
    return redirect('/myapp/admin_view_officer/#about')

def delete_department(request,id):
    a=DepartmentTable.objects.get(id=id)
    a.delete()
    return redirect('/myapp/admin_view_dept/#about')



def admin_officer(request,id):
    d=OfficerTable.objects.all()
    request.session['oid']=id
    return render(request,'admin/AdminOfficer.html',{'data':d})

def send_action(request):
    action=request.POST['action']
    officer=request.POST['officer']
    ob=complaint.objects.get(id=request.session['oid'])
    ob.action=action
    ob.OFFICER_id=officer
    ob.save()
    return redirect('/myapp/admin_view_complaints/')



def admin_verify_akshaya(request):
    ob=AkshayaTable.objects.all()
    return render(request,'admin/AdminVerifyAkshaya.html',{"data":ob})

def admin_view_alerts(request):
    data = EmergencyAlert.objects.all().order_by('-date')
    return render(request,'admin/AdminViewAlerts.html',{'data': data})

def admin_view_complaints(request):
    ob = complaint.objects.all()
    return render(request,'admin/AdminViewComplaints.html',{"data":ob})


def admin_view_dept(request):

    ob=DepartmentTable.objects.all()
    return render(request,'admin/AdminViewDept.html',{"data":ob})

def admin_view_emergency(request):
    a=ERTtable.objects.all()
    return render(request,'admin/AdminViewEmergencyRescue.html',{"data":a})

def admin_view_officer(request):
    d=OfficerTable.objects.all()
    return render(request,'admin/AdminViewOfficer.html',{"data":d})

def admin_view_user(request):
    ob=UserTable.objects.all()
    return render(request,'admin/AdminViewUser.html',{'data':ob})

def admin_view_user_feedback(request):
    ob=feedback.objects.all()
    return render(request,'admin/AdminViewUsrFdbck.html',{'data':ob})


def officer_home(request):
    return render(request, 'officer/officer_home.html')

def add_contact(request):
    return render(request,'officer/Add Contact.html')

def add_contact_post(request):
    name=request.POST['name']
    email=request.POST['email']
    phone=request.POST['phone']

    obj=EmergencyContact()
    obj.name=name
    obj.email=email
    obj.PhoneNumber=phone
    obj.OFFICER=OfficerTable.objects.get(LOGIN=request.user.id)
    obj.save()
    return redirect('/myapp/view_emergency_contact/#about')

def billing_staff(request):
    return render(request,'officer/Billing Staff.html')

def billing_staff_post(request):
    print(request.POST,"kkkkkkkkkkk")
    Name = request.POST['name']
    dob = request.POST['dob']
    gender = request.POST['gender']
    photo = request.FILES['photo']
    Place = request.POST['place']
    Pincode = request.POST['pincode']
    District = request.POST['district']
    username = request.POST['username']
    password = request.POST['password']
    email = request.POST['email']
    phone = request.POST['phone']

    print(dob,"zxcvbnm,")
    user = User.objects.create_user(username=username, password=password)
    user.save()
    user.groups.add(Group.objects.get(name="Billingstaff"))

    ab = billinfstaff()



    ab.name = Name
    ab.LOGIN = user
    ab.DOB = dob
    ab.gender = gender
    ab.Photo = photo
    ab.address = Place
    ab.email = email
    ab.phone = phone
    ab.pincode = Pincode
    ab.district = District

    ab.save()
    return redirect('/myapp/view_billing_staff/#about')



def officer_module(request):
    return render(request,'officer/Officer module.html')
def view_alerts(request):
    data = EmergencyAlert.objects.all().order_by('-date')
    return render(request,'officer/View Alerts.html',{'data': data})
def view_billing_staff(request):
    ab=billinfstaff.objects.all()
    return render(request,'officer/View billing Staff.html',{'data':ab})


def delete_billing_staff(request,id):
    a=billinfstaff.objects.get(LOGIN=id)
    a.delete()
    User.objects.get(id=id).delete()
    return redirect('/myapp/view_billing_staff/#about')


def edit_billing_staff(request,id):
    officer=billinfstaff.objects.get(id=id)
    request.session['bid']=id
    return render(request,'officer/edit_billingstaff.html',{'data':officer})

def edit_billing_staff_post(request):
    print(request.POST,"kkkkkkkkkkk")
    Name = request.POST['name']
    dob = request.POST['dob']
    gender = request.POST['gender']
    Place = request.POST['place']
    Pincode = request.POST['pincode']
    District = request.POST['district']
    email = request.POST['email']
    phone = request.POST['phone']


    ab = billinfstaff.objects.get(id=request.session['bid'])
    if 'photo' in request.FILES:
        photo = request.FILES['photo']
        ab.Photo = photo
        ab.save()

    ab.name = Name
    ab.DOB = dob
    ab.gender = gender
    ab.address = Place
    ab.email = email
    ab.phone = phone
    ab.pincode = Pincode
    ab.district = District

    ab.save()
    return redirect('/myapp/view_billing_staff/#about')




def view_complaints(request):
    res=complaint.objects.filter(OFFICER__LOGIN_id=request.user.id)
    return render(request,'officer/View complaints.html',{'data':res})

def send_reply(request,id):
    request.session['cid']=id
    return render(request,'officer/reply.html')


def send_reply_post(request):
    reply=request.POST['reply']
    ob=complaint.objects.get(id=request.session['cid'])
    ob.reply=reply
    ob.save()
    return redirect('/myapp/view_complaints/')

def view_emergency_contact(request):
    res=EmergencyContact.objects.filter(OFFICER__LOGIN_id=request.user.id)
    return render(request,'officer/View emergency contact.html',{'data':res})


def edit_contact(request,id):
    c=EmergencyContact.objects.get(id=id)
    request.session['contact_id']=id
    return render(request,'officer/Edit Contact.html',{'data':c})

def edit_contact_post(request):
    name=request.POST['name']
    email=request.POST['email']
    phone=request.POST['phone']
    obj=EmergencyContact.objects.get(id=request.session['contact_id'])
    obj.name=name
    obj.email=email
    obj.PhoneNumber=phone
    obj.OFFICER=OfficerTable.objects.get(LOGIN=request.user.id)
    obj.save()
    return redirect('/myapp/view_emergency_contact/#about')



def view_notification_from_ert(request):
    return render(request,'officer/View notification from ERT.html')



def akshaya_home(request):
    return render(request, 'akshaya/akshaya_home.html')

def add_services(request):
    return render(request,'akshaya/Add services.html')

def add_services_post(request):
    service = request.POST['service']
    details = request.POST['details']
    price = request.POST['price']

    c = AkshayaService()
    c.service = service
    c.details = details
    c.price = price
    c.akshaya=AkshayaTable.objects.get(LOGIN=request.user.id)
    c.save()
    return render(request,'akshaya/Add services.html')

def edit_service(request,id):
    request.session['id'] = id
    a = AkshayaService.objects.get(id=id)

    return render(request,'akshaya/edit service.html',{"data":a})

def edit_service_post(request):
    service = request.POST['service']
    details = request.POST['details']
    price = request.POST['price']

    c = AkshayaService.objects.get(id=request.session['id'])


    c.service = service
    c.details = details
    c.price = price
    # c.akshaya = AkshayaTable.objects.get(LOGIN=request.user.id)
    c.save()

    return redirect('/myapp/view_services/#about')

def delete_service(request,id):
    a=AkshayaService.objects.get(id=id)
    a.delete()
    return redirect('/myapp/view_services/#about')



def delete_contact(request,id):
    a=EmergencyContact.objects.get(id=id)
    a.delete()
    return redirect('/myapp/view_emergency_contact/#about')


def akshaya_registration(request):
    return render(request,'akshaya/akshaya module.html')

def akshaya_registration_post(request):
    name = request.POST['name']
    email = request.POST['email']
    PhoneNumber = request.POST['phone']
    place = request.POST['place']
    pincode = request.POST['pincode']
    district = request.POST['district']
    sinceyear = request.POST['year']
    Photo = request.FILES['photo']
    proof = request.FILES['proof']
    username=request.POST['username']
    password=request.POST['password']
    latitude = request.POST['latitude']
    longitude = request.POST['longitude']

    user = User.objects.create_user(username=username, password=password)
    user.save()
    user.groups.add(Group.objects.get(name="Akshaya"))

    a = AkshayaTable()
    a.name = name
    a.email= email
    a.PhoneNumber=PhoneNumber
    a.place = place
    a.pincode=pincode
    a.district=district
    a.since_year = sinceyear
    a.Photo=Photo
    a.proof=proof
    a.status='pending'
    a.LOGIN=user
    a.latitude=latitude
    a.longitude=longitude
    a.save()
    return redirect('/myapp/login_get/#about')



def change_password(request):
    return render(request,'akshaya/change password.html')
def change_password_POST(request):
    current_password = request.POST['current password']
    new_password = request.POST['new password']
    confirm_password = request.POST['confirm password']

    f=check_password(current_password,request.user.password)
    if f:
        if new_password == confirm_password:
            user = request.user
            user.set_password(confirm_password)
            user.save()
            messages.success(request,"password changed successfully.Please log in again.")
            return redirect('/myapp/login_get/')
        else:
            messages.error(request,"new password and confirm password do not match.")
            return redirect('/myapp/change_password/')
    else:
        messages.error(request, "current password is incorrect.")
        return redirect('/myapp/change_password/')


def upload(request):
    return render(request,'akshaya/upload.html')
def view_akshaya_services(request):
    return render(request,'akshaya/view akshaya services.html')
def view_payment_history(request):
    return render(request,'akshaya/view payment history.html')


# def view_service_request(request):
#     ob=ServiceRequest.objects.all()
#     return render(request,'akshaya/View service request.html',{"data":ob})


def view_services(request):
    ob = AkshayaService.objects.all
    return render(request,'akshaya/view services.html',{"data": ob})


def billingstaff_home(request):
    return render(request,'billingstaff/billingstaff_home.html')

def billingiewprofile(request):
    a=billinfstaff.objects.get(LOGIN=request.user.id)
    return render(request,'billingstaff/billingiewprofile.html',{'data':a})

def billingupdate(request):
    a=billinfstaff.objects.get(LOGIN_id=request.user.id)
    return render(request,'billingstaff/billingupdate.html',{'data':a})

def billingupdate_post(request):
    print(request.POST,"kkkkkkkkkkk")
    Name = request.POST['name']
    dob = request.POST['dob']
    gender = request.POST['gender']
    Place = request.POST['place']
    Pincode = request.POST['pincode']
    District = request.POST['district']
    email = request.POST['email']
    phone = request.POST['phone']


    ab = billinfstaff.objects.get(LOGIN_id=request.user.id)

    if 'photo' in request.FILES:
        photo = request.FILES['photo']
        ab.Photo = photo
        ab.save()

    ab.name = Name
    ab.DOB = dob
    ab.gender = gender
    ab.address = Place
    ab.email = email
    ab.phone = phone
    ab.pincode = Pincode
    ab.district = District

    ab.save()
    return redirect('/myapp/billingiewprofile/#about')




def viewUser(request):
    a=UserTable.objects.all()
    return render(request,'billingstaff/viewUser.html',{"data":a})

###################################################

def Add_KSEB_bill_get(request,id):
    request.session['user_id']=id
    return render (request,'billingstaff/addKSEBbill.html')


def Add_KSEB_bill_post(request):
    branch_name=request.POST['branch_name']
    consumer_no=request.POST['consumer_no']
    meter_no=request.POST['meter_no']
    charge_amount=request.POST['charge_amount']
    month=request.POST['month']
    due_date=request.POST['due_date']
    a=KSEB()
    a.branch_name=branch_name
    a.consumer_no=consumer_no
    a.meter_no=meter_no
    a.charge_amount=charge_amount
    a.month=month
    a.status="pending"
    a.due_date=due_date
    a.date=datetime.now().today()
    a.USER_id=request.session['user_id']
    a.BILLINGSTAFF=billinfstaff.objects.get(LOGIN=request.user.id)
    a.save()
    k=request.session['user_id']
    return redirect(f'/myapp/view_KSEB_bill/{k}')

def view_KSEB_bill(request,id):
    a=KSEB.objects.filter(BILLINGSTAFF__LOGIN_id=request.user.id,USER_id=id)
    return render(request,'billingstaff/viewKSEBbill.html',{'data':a})

def delete_KSEB_bill(request,id):
    KSEB.objects.get(id=id).delete()
    return redirect(f'/myapp/view_KSEB_bill/{id}')



def EDIT_KSEB_bill_get(request,id):
    request.session['kseb_id']=id
    a=KSEB.objects.get(id=id)
    return render (request,'billingstaff/EDITKSEBbill.html',{'data':a})


def EDIT_KSEB_bill_post(request):
    branch_name=request.POST['branch_name']
    consumer_no=request.POST['consumer_no']
    meter_no=request.POST['meter_no']
    charge_amount=request.POST['charge_amount']
    month=request.POST['month']
    a=KSEB.objects.get(id=request.session['kseb_id'])
    a.branch_name=branch_name
    a.consumer_no=consumer_no
    a.meter_no=meter_no
    a.charge_amount=charge_amount
    a.month=month
    a.date=datetime.now().today()
    a.USER_id=request.session['user_id']
    a.BILLINGSTAFF=billinfstaff.objects.get(LOGIN=request.user.id)
    a.save()
    k=request.session['user_id']
    return redirect(f'/myapp/view_KSEB_bill/{k}')


################################################################3


def Add_KWA_bill_get(request,id):
    request.session['user_id']=id
    return render (request,'billingstaff/addKWAbill.html')

def Add_KWA_bill_post(request):
    charge_amount=request.POST['charge_amount']
    bill_no=request.POST['bill_no']
    month=request.POST['month']
    due_date = request.POST['due_date']
    a=KWA()
    a.charge_amount=charge_amount
    a.bill_no=bill_no
    a.month=month
    a.status = "pending"
    a.due_date=due_date
    a.date = datetime.now().today()
    a.USER_id = request.session['user_id']
    a.BILLINGSTAFF = billinfstaff.objects.get(LOGIN=request.user.id)
    a.save()
    k = request.session['user_id']
    return redirect(f'/myapp/view_KWA_bill/{k}')

def view_KWA_bill(request,id):
    a=KWA.objects.filter(BILLINGSTAFF__LOGIN_id=request.user.id,USER_id=id)
    return render(request,'billingstaff/viewKWAbill.html',{'data':a})



def delete_KWA_bill(request,id):
    KWA.objects.get(id=id).delete()
    return redirect(f'/myapp/view_KWA_bill/{id}')


def EDIT_KWA_bill_get(request,id):
    request.session['kwa_id']=id
    a=KWA.objects.get(id=id)
    return render (request,'billingstaff/editKWAbill.html',{'data':a})


def EDIT_KWA_bill_post(request):
    charge_amount = request.POST['charge_amount']
    bill_no = request.POST['bill_no']
    month = request.POST['month']
    a = KWA.objects.get(id=request.session['kwa_id'])
    a.charge_amount = charge_amount
    a.bill_no = bill_no
    a.month = month
    a.date = datetime.now().today()
    a.USER_id = request.session['user_id']
    a.BILLINGSTAFF = billinfstaff.objects.get(LOGIN=request.user.id)
    a.save()
    k = request.session['user_id']
    return redirect(f'/myapp/view_KWA_bill/{k}')




def change_pass(request):
    return render(request,'billingstaff/ChangePass.html')

def change_pass_POST(request):
    current_password = request.POST['current password']
    new_password = request.POST['new password']
    confirm_password = request.POST['confirm password']

    f=check_password(current_password,request.user.password)
    if f:
        if new_password == confirm_password:
            user = request.user
            user.set_password(confirm_password)
            user.save()
            messages.success(request,"password changed successfully.Please log in again.")
            return redirect('/myapp/login_get/')
        else:
            messages.error(request,"new password and confirm password do not match.")
            return redirect('/myapp/change_pass/')
    else:
        messages.error(request, "current password is incorrect.")
        return redirect('/myapp/change_pass/')







############################################3



def user_registration(request):
    name=request.POST['name']
    photo=request.FILES['photo']
    place=request.POST['place']
    pincode=request.POST['pincode']
    district=request.POST['district']
    email=request.POST['email']
    PhoneNumber=request.POST['phonenumber']
    DOB=request.POST['DOB']
    gender=request.POST['gender']
    username=request.POST['username']
    password=request.POST['password']

    user=User.objects.create_user(username=username,password=password,email=email,first_name=password)
    user.save()
    user.groups.add(Group.objects.get(name="User"))

    obj=UserTable()
    obj.name=name
    obj.LOGIN=user
    obj.Photo=photo
    obj.place=place
    obj.pincode=pincode
    obj.district=district
    obj.email=email
    obj.PhoneNumber=PhoneNumber
    obj.DOB=DOB
    obj.gender=gender
    obj.save()
    return JsonResponse({'status':'ok'})


def FlutterLogin(request):
    username=request.POST['username']
    password=request.POST['password']
    user=authenticate(request,username=username,password=password)
    print(user,"aaaaaaaaaaaaaaa")
    if user is not None:
        if user.groups.filter(name="User").exists():
            print("kkkkkk")
            return JsonResponse({'status':'ok','lid':user.id,'type':'user'})
        elif user.groups.filter(name="EmergencyRescueTeam").exists():
            return JsonResponse({'status':'ok','lid':user.id,'type':'ert'})
        else:
            return JsonResponse({'status':'fail'})
    else:
        return JsonResponse({'status': 'fail'})



def Viewakshaya(request):
    ob=AkshayaTable.objects.all()
    mdata=[]
    for i in ob:
        data={
            'id':i.id,
            'name':i.name,
            'email':i.email,
            'PhoneNumber':i.PhoneNumber,
            'place':i.place,
            'Photo':i.Photo.url,
        }
        mdata.append(data)
    return JsonResponse({'status':'ok','data':mdata})


def ViewAkshayaService(request):
    aid=request.POST['aid']
    ob=AkshayaService.objects.filter(akshaya_id=aid)
    mdata=[]
    for i in ob:
        data={
            # 'akshaya':i.akshaya,
            'id': i.id,
            'service':i.service,
            'details':i.details,
            'price':i.price,
        }
        mdata.append(data)
    return JsonResponse({'status':'ok','data':mdata})


def Viewnotification(request):
    ob = notification.objects.all()
    mdata = []
    for i in ob:
        data = {
            'date': i.date,
            'notification': i.notification,
            'title': i.title,
            'name': i.ERT.name,
        }
        mdata.append(data)
    return JsonResponse({'status': 'ok', 'data': mdata})


def user_view_kseb_bill(request):
    lid=request.POST['lid']
    print(lid,'lllllllll')
    ob = KSEB.objects.filter(USER__LOGIN_id=lid)
    mdata = []
    for i in ob:
        data = {
            'id': str(i.id),
            'branch_name': str(i.branch_name),
            'date': str(i.date),
            'status':str(i.status),
            'consumer_no':str(i.consumer_no),
            'meter_no':str(i.meter_no),
            'charge_amount':str(i.charge_amount),
            'month':str(i.month),
            'due_date':str(i.due_date),

        }
        mdata.append(data)
    print(mdata,'llllll')
    return JsonResponse({'status': 'ok', 'data': mdata})


def user_view_kwa_bill(request):
    lid = request.POST['lid']
    ob = KWA.objects.filter(USER__LOGIN_id=lid)
    mdata = []
    for i in ob:
        data = {
            'id': str(i.id),

            'date': str(i.date),
            'charge_amount': str(i.charge_amount),
            'month': str(i.month),
            'due_date': str(i.due_date),
            'bill_no': str(i.bill_no),
            'status': str(i.status),

        }
        mdata.append(data)
    return JsonResponse({'status': 'ok', 'data': mdata})


def ViewEmergencyContact(request):
    ob = EmergencyContact.objects.all()
    mdata = []
    for i in ob:
        data = {
            'name': i.name,
            'email': i.email,
            'PhoneNumber': i.PhoneNumber,
            'OFFICER': i.OFFICER.name,
            'department': i.department.name,
        }
        mdata.append(data)
    return JsonResponse({'status': 'ok', 'data': mdata})


def ViewRequestTable(request):
    ob = RequestTable.objects.all()
    mdata = []
    for i in ob:
        data = {
            'id': i.id,
            'USER': i.USER,
            'ERT': i.ERT,
            'status': i.status,
            'date': i.date,
        }
        mdata.append(data)
    return JsonResponse({'status': 'ok', 'data': mdata})


def Viewfeedback(request):
    ob = feedback.objects.all()
    mdata = []
    for i in ob:
        data = {
            'date': i.date,
            'feedback': i.feedback,
            'rating': i.rating,
            'USER': i.USER,

        }
        mdata.append(data)
    return JsonResponse({'status': 'ok', 'data': mdata})


from django.http import JsonResponse

def Viewcomplaint(request):
    lid = request.POST['lid']
    ob = complaint.objects.filter(USER__LOGIN_id=lid)

    mdata = []

    for i in ob:
        photo_url = request.build_absolute_uri(i.Photo.url) if i.Photo else ""

        data = {
            'date': str(i.date),
            'user_name': i.USER.name,        # ✅ use a field
            'officer_name': i.OFFICER.name if i.OFFICER else '',
            'complaint': i.complaint,
            'photo': photo_url,
            'reply': i.reply,
            'action': i.action,
        }

        mdata.append(data)

    return JsonResponse({'status': 'ok', 'data': mdata})


def ViewERTtable(request):
    # lid = request.POST['lid']
    ob = ERTtable.objects.all()
    mdata = []

    for i in ob:
        Photo_url = request.build_absolute_uri(i.Photo.url) if i.Photo else ""

        data = {
            'id': i.id,
            'name': i.name,
            'Photo': Photo_url,
            'PhoneNumber': i.PhoneNumber,
            'email': i.email,
            'place': i.place,
            'pincode': i.pincode,
            'district': i.district,
        }
        mdata.append(data)

    return JsonResponse({'status': 'ok', 'data': mdata})


def userrequest(request):
    lid=request.POST['lid']
    print("dfghhhhhhhhhhhh")
    ertid=request.POST['ertid']
    print(ertid,"hhhhhhhhh")
    a=RequestTable()
    a.USER=UserTable.objects.get(LOGIN=lid)
    a.ERT_id=ertid
    a.status="pending"
    a.date=datetime.now().today()
    a.save()

    return JsonResponse({'status': 'ok'})



def Sendcomplaint(request):
    lid=request.POST['lid']
    officer_id=request.POST['officer_id']
    complaints=request.POST['complaint']
    Photo=request.FILES['Photo']
    ob=complaint()
    ob.USER=UserTable.objects.get(LOGIN=lid)
    ob.OFFICER=OfficerTable.objects.get(id=officer_id)
    ob.complaint=complaints
    ob.Photo=Photo
    ob.date=datetime.now().date()
    ob.reply="pending"
    ob.action="pending"
    ob.save()
    return JsonResponse({"status":'ok'})

def sendemergencymessage(request):
    lid = request.POST['lid']
    alerts=request.POST['alert']
    latitude=request.POST['latitude']
    longitude=request.POST['longitude']

    ob=EmergencyAlert()
    ob.USER=UserTable.objects.get(LOGIN_id=lid)
    ob.alert=alerts
    ob.latitude=latitude
    ob.longitude=longitude
    ob.date = datetime.now().date()
    ob.save()
    return JsonResponse({"status":'ok'})


def sendfeedback(request):
    lid = request.POST['lid']
    feedbacks =request.POST['feedback']
    rating=request.POST['rating']

    ob = feedback()
    ob.USER=UserTable.objects.get(LOGIN_id=lid)
    ob.feedback = feedbacks
    ob.rating = rating
    ob.date = datetime.now().date()
    ob.save()
    return JsonResponse({"status": 'ok'})

def sendcomplaint(request):
    lid=request.POST['lid']
    complaints=request.POST['complaint']
    Photo=request.FILES['photo']

    ob=complaint()
    ob.USER = UserTable.objects.get(LOGIN_id=lid)
    ob.OFFICER_id=7
    ob.complaint = complaints
    ob.Photo = Photo
    ob.date = datetime.now().date()
    ob.reply='pending'
    ob.action='pending'
    ob.save()
    return JsonResponse({"status": 'ok'})



#############ert

def ertSendNotification(request):
    lid=request.POST['lid']
    notifications=request.POST['notification']
    title=request.POST['title']

    ob= notification()
    ob.ERT=ERTtable.objects.get(LOGIN_id=lid)
    ob.notification = notifications
    ob.title = title
    ob.date = datetime.now().date()
    ob.save()
    return JsonResponse({"status": 'ok'})


def KSEBPayment_flutter(request):
    KSEB_bill=request.POST['ksebid']
    charge_amount=request.POST['amount']
    ob= KSEBPayment()
    ob.KSEB_bill_id = KSEB_bill
    ob.charge_amount = float(charge_amount)
    ob.status="paid"
    ob.date = datetime.now().date()
    ob.save()

    KSEB.objects.filter(id=ob.id).update(status="paid")
    return JsonResponse({"status": 'ok'})


def KWAPayment(request):
    KWA_bill=request.POST['kwaid']
    charge_amount=request.POST['amount']
    ob= KWA_payment()
    ob.KWA_bill = KWA.objects.get(id=KWA_bill)
    ob.charge_amount = charge_amount
    ob.status="paid"
    ob.date = datetime.now().date()
    ob.save()
    p=KWA.objects.get(id=KWA_bill)
    p.status="paid"
    p.save()
    KWA.objects.filter(id=ob.id).update(status="paid")

    return JsonResponse({"status": 'ok'})


def ertviewnotification(request):
    lid=request.POST['lid']
    ob = notification.objects.filter(ERT__LOGIN_id=lid)
    mdata = []
    for i in ob:
        data = {
            'date': i.date,
            'notification': i.notification,
            'title': i.title,
            # 'ERT': i.ERT,
        }
        mdata.append(data)
    return JsonResponse({'status': 'ok', 'data': mdata})


from django.http import JsonResponse
from math import radians, cos, sin, asin, sqrt
from .models import AkshayaTable

# Haversine formula to calculate distance between two lat/lon points
def haversine(lat1, lon1, lat2, lon2):
    R = 6371  # Earth radius in KM
    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)
    a = sin(dlat/2)**2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon/2)**2
    c = 2 * asin(sqrt(a))
    return R * c

def nearby_akshaya(request):
    # try:
    lat = float(request.GET.get('lat'))
    lon = float(request.GET.get('lon'))
    print(lat,lon,"kkkkkkkkkkkkkkkk")
    # except (TypeError, ValueError):
    #     return JsonResponse({"status": "error", "message": "Invalid latitude or longitude"}, status=400)

    centers = AkshayaTable.objects.filter(status="Accepted")
    result = []

    for c in centers:
        distance = haversine(lat, lon, c.latitude, c.longitude)
        if distance <= 10:  # filter centers within 10 KM
            result.append({
                "id": c.id,
                "name": c.name,
                "place": c.place,
                "district": c.district,
                "phone": c.PhoneNumber,
                "distance": round(distance, 2),
            })

    return JsonResponse({"status": "ok", "data": result})


def Accept_Akshaya(request,id):
    ob=AkshayaTable.objects.get(id=id)
    ob.status='Accepted'
    ob.save()
    return redirect('/myapp/admin_verify_akshaya')


def Reject_Akshaya(request,id):
    ob=AkshayaTable.objects.get(id=id)
    ob.status='Rejected'
    ob.save()
    return redirect('/myapp/admin_verify_akshaya')


import google.generativeai as genai
from PIL import Image
import json
genai.configure(api_key="AIzaSyBu6obef19u6aJjrVz2aYaXsytdkAAcDKU")

import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import google.generativeai as genai

@csrf_exempt
def gemini_chat(request):
    if request.method != "POST":
        return JsonResponse({"error": "Invalid request method"}, status=405)

    try:
        body = json.loads(request.body.decode("utf-8"))
        message = body.get("message", "").strip()

        if not message:
            return JsonResponse({"response": "Please enter a message."})

        # Gemini configuration
        model = genai.GenerativeModel("gemini-2.5-flash")
        result = model.generate_content(message)

        answer = result.text.replace("**", "")

        return JsonResponse({
            "response": answer
        })

    except Exception as e:
        print(e)
        return JsonResponse({
            "response": "Server error occurred",
            "error": str(e)
        }, status=500)



def view_emergency_contacts(request):
    contacts = EmergencyContact.objects.all()

    data = []
    for c in contacts:
        data.append({
            "id": c.id,
            "name": c.name,
            "email": c.email,
            "phone": str(c.PhoneNumber),
            "officer": c.OFFICER.name if c.OFFICER else ""
        })

    return JsonResponse({
        "status": "ok",
        "data": data
    })


def ViewRequestStatus(request):
    lid=request.POST['lid']
    ob=RequestTable.objects.filter(USER__LOGIN__id=lid)
    mdata=[]
    for i in ob:
        data=dict(
            id=i.id,
            ERT=i.ERT.name,
            ERT_photo=i.ERT.Photo.url,
            status=i.status,
            date=i.date,
            ERT_id=i.ERT.LOGIN.id,
            longitude=i.ERT.longitude,
            latitude=i.ERT.latitude

        )
        mdata.append(data)
    return JsonResponse({'status':'ok','data':mdata})



def ErtViewUserRequests(request):
    lid=request.POST['lid']
    ob=RequestTable.objects.filter(ERT__LOGIN__id=lid)
    mdata=[]
    for i in ob:
        data=dict(
            id=i.id,
            USER=i.USER.name,
            USER_photo=i.USER.Photo.url,
            status=i.status,
            date=i.date,
            USER_id=i.USER.LOGIN.id,
            longitude=i.USER.longitude,
            latitude=i.USER.latitude

        )
        mdata.append(data)
    return JsonResponse({'status':'ok','data':mdata})

def UpdateStatus(request):
    rid=request.POST['rid']
    ob=RequestTable.objects.get(id=rid)
    ob.status=request.POST['status']
    ob.save()
    return JsonResponse({'status':'ok'})


def User_sendchat(request):
    FROM_id=request.POST['from_id']
    TOID_id=request.POST['to_id']
    print((FROM_id,TOID_id))
    msg=request.POST['message']

    from  datetime import datetime
    c=ChatTable()
    c.sender_id=FROM_id
    c.receiver_id=TOID_id
    c.message=msg
    c.date=datetime.now()
    c.save()
    return JsonResponse({'status':"ok"})


def User_viewchat(request):
    fromid = request.POST['from_id']
    toid = request.POST['to_id']
    # lmid = request.POST["lastmsgid"]
    from django.db.models import Q

    res = ChatTable.objects.filter(Q(sender_id=fromid, receiver_id=toid) | Q(sender_id=toid, receiver_id=fromid)).order_by('id')
    l = []

    for i in res:
        l.append({"id": i.id, "msg": i.message, "from": i.sender_id, "date": i.date, "to": i.receiver_id})

    return JsonResponse({"status":"ok",'data':l})


def ErtUpdateLocation(request):
    lid=request.POST['lid']
    ob=ERTtable.objects.get(LOGIN__id=lid)
    ob.longitude=request.POST['longitude']
    ob.latitude=request.POST['latitude']
    ob.save()
    return JsonResponse({'status':'ok'})


def UserUpdateLocation(request):
    lid=request.POST['lid']
    ob=UserTable.objects.get(LOGIN__id=lid)
    ob.longitude=request.POST['longitude']
    ob.latitude=request.POST['latitude']
    ob.save()
    return JsonResponse({'status':'ok'})







from django.http import JsonResponse
from django.core.files.storage import FileSystemStorage
from django.utils import timezone
import os

# from .classify import predict_image

from .models import DepartmentTable, OfficerTable, UserTable, complaint

LABEL_TO_DEPT = {
    "G": "Waste",
    "e": "Electricity",
    "r": "Road",
    "w": "Water",
    "f": "Fire"
}
from .new_prediction import predict_fn


def predict(request):
    print(request.FILES)
    if request.method == 'POST' and 'photo' in request.FILES:
        print(request.POST,"************************************************************")
        photo = request.FILES['photo']
        comp = request.POST['complaint']
        # latitude = request.POST['latitude']
        # longitude = request.POST['longitude']
        lid = request.POST['lid']

        fs = FileSystemStorage()
        filename = fs.save(photo.name, photo)
        save_path = os.path.join(fs.location, filename)

        # ML prediction
        label, score = predict_fn(save_path)
        print(label,score,"====================")
        dept_name = LABEL_TO_DEPT.get(label, "Others")
        print(dept_name,"dept_name")

        department = DepartmentTable.objects.filter(DepartmentName=dept_name).first()
        print(department)
        if not department:
            return JsonResponse({"status": "error", "message": "Department not found"})

        officer = OfficerTable.objects.filter(DEPARTMENT=department).first()
        print(officer)
        if not officer:
            return JsonResponse({"status": "error", "message": "No officer available"})

        user = UserTable.objects.get(LOGIN_id=lid)

        # Save complaint with location
        complaint.objects.create(
            USER=user,
            complaint=comp,
            Photo=filename,
            reply="pending",
            OFFICER=officer,
            date=timezone.now().date(),
            # latitude=float(latitude),
            # longitude=float(longitude),
            action="pending"
        )

        print("kkkkkkkkkkkkkkkkkkkkkk")

        return JsonResponse({
            "status": "ok",
            "label": label,
            "department": dept_name,
            "officer": officer.name,
            "score": score
        })
    print("errrrrrrrrrrrrrrrrrr")
    return JsonResponse({"status": "error", "message": "No file uploaded"})


# def _update_location(request):
#     lid=request.POST['lid']
#     lat=request.POST['lat']
#     lon=request.POST['lon']
#     dobj=complaint_table()
#     if complaint_table.objects.filter(user__login_id=lid).exists():
#         dobj = complaint_table.objects.get(user__login_id=lid)
#     dobj.latitude=lat
#     dobj.longitude=lon
#     # dobj.LOGIN_id=lid
#     dobj.save()
#     return JsonResponse({'status':'ok'})

from django.http import JsonResponse

def view_profile_user(request):
    try:
        lid = request.POST.get('lid')

        if not lid:
            return JsonResponse({
                "status": "error",
                "message": "lid not received"
            })

        a = UserTable.objects.filter(LOGIN_id=lid).first()

        if not a:
            return JsonResponse({
                "status": "error",
                "message": "User not found"
            })

        return JsonResponse({
            "status": "ok",
            "name": a.name,
            "photo": request.build_absolute_uri(a.Photo.url if a.Photo else ""),
            "place": a.place,
            "pincode": a.pincode,
            "district": a.district,
            "email": a.email,
            "PhoneNumber": a.PhoneNumber,
            "DOB": a.DOB,
            "gender": a.gender,
        })

    except Exception as e:
        return JsonResponse({
            "status": "error",
            "message": str(e)
        })


def user_edit_prof(request):
    name=request.POST['name']
    lid=request.POST['lid']
    place=request.POST['place']
    pincode=request.POST['pincode']
    district=request.POST['district']
    email=request.POST['email']
    PhoneNumber=request.POST['phonenumber']
    DOB=request.POST['DOB']
    gender=request.POST['gender']


    obj=UserTable.objects.get(LOGIN_id=lid)
    obj.name=name
    if 'photo' in request.FILES:
        obj.Photo=request.FILES['photo']
    obj.place=place
    obj.pincode=pincode
    obj.district=district
    obj.email=email
    obj.PhoneNumber=PhoneNumber
    obj.DOB=DOB
    obj.gender=gender
    obj.save()
    return JsonResponse({'status':'ok'})