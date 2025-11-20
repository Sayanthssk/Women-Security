from email.headerregistry import Address
from django.db import models

# Create your models here.
class LoginTable(models.Model):
    Username=models.CharField(max_length=100,null=True,blank=True)
    Password=models.CharField(max_length=100,null=True,blank=True)
    Status=models.CharField(max_length=100,null=True,blank=True)

class CollegeTable(models.Model):
    College_name=models.CharField(max_length=100,null=True,blank=True)
    Phone_Number=models.BigIntegerField(null=True,blank=True)
    Email=models.CharField(max_length=100,null=True,blank=True)
    Address=models.CharField(max_length=1500,null=True,blank=True)

class UserTable(models.Model):
    Name=models.CharField(max_length=100,null=True,blank=True)
    Phone_number=models.BigIntegerField()
    Email=models.CharField(max_length=100,null=True,blank=True)
    Gender=models.CharField(max_length=15,null=True,blank=True)
    Age=models.IntegerField()
    College_id=models.ForeignKey(CollegeTable,on_delete=models.CASCADE,null=True,blank=True)
    login_id=models.ForeignKey(LoginTable, on_delete=models.CASCADE, null=True,blank=True)

class ComplaintTable(models.Model):
    USERID=models.ForeignKey(UserTable,on_delete=models.CASCADE,null=True,blank=True)
    file = models.FileField(upload_to='complaints', null=True, blank=True)
    Complaints=models.CharField(max_length=1500,null=True,blank=True)
    Reply=models.CharField(max_length=1500,null=True,blank=True)
    date=models.DateField(auto_now_add=True)

class PoliceTable(models.Model):
    login_id=models.ForeignKey(LoginTable,on_delete=models.CASCADE,null=True,blank=True)
    Name=models.CharField(max_length=100,null=True,blank=True)
    Phone_number=models.BigIntegerField()
    Email=models.CharField(max_length=100,null=True,blank=True)
    Gender=models.CharField(max_length=15,null=True,blank=True)
    post=models.CharField(max_length=100,null=True,blank=True)
    Stationaddress=models.CharField(max_length=1000,null=True,blank=True)
    station = models.CharField(max_length=100, null=True, blank=True)

class EmergencyTable(models.Model):
    USERID=models.ForeignKey(UserTable,on_delete=models.CASCADE,null=True,blank=True)
    Name=models.CharField(max_length=100,null=True,blank=True)
    Phone_number=models.BigIntegerField()

class LocationTable(models.Model):
    login_id=models.ForeignKey(LoginTable,on_delete=models.CASCADE,null=True,blank=True)
    latitude=models.CharField(max_length=50,null=True,blank=True)
    longitude=models.CharField(max_length=50,null=True,blank=True)

class LawyerTable(models.Model):
    login_id=models.ForeignKey(LoginTable,on_delete=models.CASCADE,null=True,blank=True)
    Name=models.CharField(max_length=100,null=True,blank=True)
    Phone_number=models.BigIntegerField()
    Email=models.CharField(max_length=100,null=True,blank=True)
    Gender=models.CharField(max_length=15,null=True,blank=True)
    Qualification=models.CharField(max_length=100,null=True,blank=True)

class TeacherTable(models.Model):
    login_id=models.ForeignKey(LoginTable,on_delete=models.CASCADE,null=True,blank=True)
    College_id=models.ForeignKey(CollegeTable,on_delete=models.CASCADE,null=True,blank=True)
    Name=models.CharField(max_length=100,null=True,blank=True)
    Phone_number=models.BigIntegerField(max_length=20,null=True,blank=True)
    Email=models.CharField(max_length=100,null=True,blank=True)
    Gender=models.CharField(max_length=15,null=True,blank=True)
    Qualification=models.CharField(max_length=100,null=True,blank=True)

class FeedbackTable(models.Model):
    login_id=models.ForeignKey(LoginTable,on_delete=models.CASCADE,null=True,blank=True)
    feedback=models.CharField(max_length=1000,null=True,blank=True)
    rating=models.IntegerField()
    date=models.DateField()

class CounsellorTable(models.Model):
    login_id=models.ForeignKey(LoginTable,on_delete=models.CASCADE,null=True,blank=True)
    Name=models.CharField(max_length=100,null=True,blank=True)
    Phone_number=models.BigIntegerField()
    Email=models.CharField(max_length=100,null=True,blank=True)
    Gender=models.CharField(max_length=15,null=True,blank=True)
    Qualification=models.CharField(max_length=100,null=True,blank=True)

class MentalHealthSupportTable(models.Model):
    login_id=models.ForeignKey(UserTable,on_delete=models.CASCADE,null=True,blank=True)
    Counsellor_id=models.ForeignKey(CounsellorTable,on_delete=models.CASCADE,null=True,blank=True)
    reason=models.CharField(max_length=1000,null=True,blank=True)
    reply=models.CharField(max_length=1000,null=True,blank=True)
    # prefer = models.CharField(max_length=100, null=True, blank=True)
    status = models.CharField(max_length=100, null=True, blank=True)
    date=models.DateTimeField(auto_now_add=True)


class MentalChat(models.Model):
    REQUEST_SIDE = (
        ("user", "User"),
        ("counsellor", "Counsellor"),
    )

    support_request = models.ForeignKey(
        MentalHealthSupportTable,
        on_delete=models.CASCADE,
        related_name="messages"
    )

    sender = models.CharField(
        max_length=20,
        choices=REQUEST_SIDE
    )

    message = models.TextField()

    timestamp = models.DateTimeField(auto_now_add=True)

    is_read = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.sender} → {self.support_request.id}"




class BookCounsellorModel(models.Model):
    USERID = models.ForeignKey(UserTable, on_delete=models.CASCADE, null=True, blank=True)
    COUNSEID = models.ForeignKey(CounsellorTable, on_delete=models.CASCADE, null=True, blank=True)
    status = models.CharField(max_length=100, null=True, blank=True)
    Date = models.DateField(null=True, blank=True)


class ChatModel(models.Model):
    USERID = models.ForeignKey(UserTable, on_delete=models.CASCADE, null=True, blank=True)
    LAWYERID = models.ForeignKey(LawyerTable, on_delete=models.CASCADE, null=True, blank=True)
    message  = models.TextField(null=True, blank=True)