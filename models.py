from django.db import models
from django.contrib.auth.models import User
# Create your models here.



class DepartmentTable(models.Model):
    DepartmentName=models.CharField(max_length=50)
    Details=models.CharField(max_length=500)

class OfficerTable(models.Model):
    LOGIN = models.ForeignKey(User,on_delete=models.CASCADE)
    name=models.CharField(max_length=50)
    email=models.CharField(max_length=50)
    PhoneNumber=models.BigIntegerField()
    DOB=models.DateField()
    gender=models.CharField(max_length=50)
    photo = models.FileField()
    place=models.CharField(max_length=50)
    pincode=models.BigIntegerField()
    district=models.CharField(max_length=50)
    DEPARTMENT = models.ForeignKey(DepartmentTable, on_delete=models.CASCADE)

class ERTtable(models.Model):
    name = models.CharField(max_length=50)
    Photo = models.FileField()
    PhoneNumber = models.BigIntegerField()
    email = models.CharField(max_length=50)
    place = models.CharField(max_length=50)
    pincode = models.BigIntegerField()
    district = models.CharField(max_length=50)
    longitude=models.FloatField(default=0)
    latitude=models.FloatField(default=0)
    LOGIN = models.ForeignKey(User, on_delete=models.CASCADE)


class UserTable(models.Model):
    name = models.CharField(max_length=50)
    Photo = models.FileField()
    place = models.CharField(max_length=50)
    pincode = models.BigIntegerField()
    district = models.CharField(max_length=50)
    email = models.CharField(max_length=50)
    PhoneNumber = models.BigIntegerField()
    DOB = models.DateField()
    gender = models.CharField(max_length=50)
    longitude = models.FloatField(default=0)
    latitude = models.FloatField(default=0)
    LOGIN = models.ForeignKey(User, on_delete=models.CASCADE)


class feedback(models.Model):
    date = models.DateField()
    feedback=models.CharField(max_length=200)
    rating=models.FloatField()
    USER = models.ForeignKey(UserTable, on_delete=models.CASCADE)


class complaint(models.Model):
    date = models.DateField()
    USER = models.ForeignKey(UserTable, on_delete=models.CASCADE)
    OFFICER= models.ForeignKey(OfficerTable, on_delete=models.CASCADE)
    complaint=models.CharField(max_length=200)
    Photo = models.FileField()
    reply = models.CharField(max_length=200)
    action = models.CharField(max_length=200)


class AkshayaTable(models.Model):
    name = models.CharField(max_length=50)
    email = models.CharField(max_length=50)
    PhoneNumber = models.BigIntegerField()
    place = models.CharField(max_length=50)
    pincode = models.BigIntegerField()
    district = models.CharField(max_length=50)
    since_year = models.IntegerField()
    Photo = models.FileField()
    proof = models.FileField()
    status = models.CharField(max_length=50)
    LOGIN= models.ForeignKey(User, on_delete=models.CASCADE)
    latitude = models.FloatField()
    longitude = models.FloatField()

# class Alert(models.Model):
#     date = models.DateField()
#     USER = models.ForeignKey(UserTable, on_delete=models.CASCADE)
#     alert = models.CharField(max_length=200)
#     latitude=models.FloatField()
#     longitude=models.FloatField()


class EmergencyContact(models.Model):
    name = models.CharField(max_length=50)
    email = models.CharField(max_length=50)
    PhoneNumber = models.BigIntegerField()
    OFFICER = models.ForeignKey(OfficerTable, on_delete=models.CASCADE)


class billinfstaff(models.Model):
    name = models.CharField(max_length=50)
    DOB = models.DateField()
    gender = models.CharField(max_length=50)
    address = models.CharField(max_length=50)
    pincode = models.BigIntegerField()
    district = models.CharField(max_length=50)
    Photo = models.FileField()
    email = models.CharField(max_length=50)
    phone = models.BigIntegerField()
    LOGIN = models.ForeignKey(User, on_delete=models.CASCADE)


class notification(models.Model):
    date = models.DateField()
    notification = models.CharField(max_length=100)
    title = models.CharField(max_length=100)
    ERT = models.ForeignKey(ERTtable, on_delete=models.CASCADE)


class EmergencyAlert(models.Model):
    USER = models.ForeignKey(UserTable, on_delete=models.CASCADE)
    date=models.DateField()
    contact=models.BigIntegerField()
    latitude=models.FloatField()
    longitude=models.FloatField()
    notification = models.CharField(max_length=100)


class RequestTable(models.Model):
    USER = models.ForeignKey(UserTable, on_delete=models.CASCADE)
    ERT = models.ForeignKey(ERTtable, on_delete=models.CASCADE)
    status = models.CharField(max_length=50)
    date=models.DateField()

class ChatTable(models.Model):
    message = models.CharField(max_length=1000)
    date = models.DateTimeField(auto_now_add=True)
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_messages')
    receiver = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_messages')


class KSEB (models.Model):
    branch_name=models.CharField(max_length=50)
    USER = models.ForeignKey(UserTable, on_delete=models.CASCADE)
    BILLINGSTAFF = models.ForeignKey(billinfstaff, on_delete=models.CASCADE)
    date=models.DateField()
    status = models.CharField(max_length=50)
    consumer_no=models.BigIntegerField()
    meter_no=models.BigIntegerField()
    charge_amount=models.BigIntegerField()
    month=models.CharField(max_length=50)
    due_date=models.DateField()
    
class KWA (models.Model):
    USER = models.ForeignKey(UserTable, on_delete=models.CASCADE)
    BILLINGSTAFF = models.ForeignKey(billinfstaff, on_delete=models.CASCADE)
    date=models.DateField()
    charge_amount=models.BigIntegerField()
    month=models.CharField(max_length=50)
    due_date=models.DateField()
    bill_no=models.IntegerField()
    status = models.CharField(max_length=50)
    
class KSEBPayment(models.Model):
    date=models.DateField()
    KSEB_bill=models.ForeignKey(KSEB,on_delete=models.CASCADE)
    status = models.CharField(max_length=50)
    charge_amount=models.FloatField()
    
class AkshayaService(models.Model):
    akshaya=models.ForeignKey(AkshayaTable,on_delete=models.CASCADE)
    service=models.CharField(max_length=50)
    details=models.CharField(max_length=200)
    price=models.BigIntegerField()
    
    
# class ServiceRequest(models.Model):
#     akshaya=models.ForeignKey(AkshayaTable,on_delete=models.CASCADE)
#     USER = models.ForeignKey(UserTable, on_delete=models.CASCADE)
#     service=models.CharField(max_length=50)
#     status = models.CharField(max_length=50)
#     date=models.DateField()

#
# class Certificate(models.Model):
#     ServiceRequest=models.ForeignKey(ServiceRequest,on_delete=models.CASCADE)
#     certificate=models.FileField()
#     date=models.DateField()
#     status = models.CharField(max_length=50)


class KWA_payment(models.Model):
    date=models.DateField()
    KWA_bill=models.ForeignKey(KWA,on_delete=models.CASCADE)
    status = models.CharField(max_length=50)
    charge_amount=models.FloatField()
    
    
class payment(models.Model):
    USER = models.ForeignKey(UserTable, on_delete=models.CASCADE)
    amount=models.BigIntegerField()
    status = models.CharField(max_length=50)
    date=models.DateField()




    
    
    



