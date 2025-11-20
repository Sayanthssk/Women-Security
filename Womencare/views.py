from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.views import View
from Womencare.forms import *
from rest_framework import status

from Womencare.serializer import *
from Womencare.models import *
from django.utils import timezone
from datetime import timedelta

last_30_days = timezone.now() - timedelta(days=30)

# Create your views here.
class Admin_home(View):
    def get(self,request):
        c = UserTable.objects.all().count()
        d = EmergencyTable.objects.all().count()
        a = CounsellorTable.objects.all().count()
        b = MentalHealthSupportTable.objects.filter(date__gte=last_30_days).count()
        return render(request, 'administration/home.html', {'c':c, 'd':d, 'a':a, 'b':b})
    

class Login_Page(View):
    def get(self, request):
        return render(request, 'administration/login.html')
    def post(self,request):
        username = request.POST['username']
        password = request.POST['password']

        try:
            obj = LoginTable.objects.get(Username=username,Password=password)
            request.session['user_id'] = obj.id

            # Handle based on user type
            if obj.Status=='admin':
                return HttpResponse('''<script>alert("Welcome back");window.location='/Admin_home'</script>''')
            if obj.Status=='Counsellor':
                return HttpResponse('''<script>alert("Welcome back");window.location='/counsellorhome'</script>''')
            else:
                return HttpResponse('''<script>alert("User not found");window.location='/'</script>''')
        except LoginTable.DoesNotExist:
            # Handle case where login details do not exist   
            return HttpResponse('''<script>alert("Invalid username or password");window.location='/'</script>''')
   
    
 # /////////////////////////// ADMIN ////////////////////////////////////

class PoliceaddPage(View):
    def get(self, request):
        return render(request, 'administration/policeadd.html')
    def post(self, request):
        c = PoliceForm(request.POST)
        if c.is_valid():
            reg = c.save(commit=False)
            police = LoginTable.objects.create(Username=reg.Email, Password=request.POST['password'],Status='Police')
            reg.login_id=police
            reg.save()
            return redirect('/PolicePage')
        

class DeletePolice(View):
    def get(self, request, id):
        c = LoginTable.objects.get(id=id)
        c.delete()
        return redirect('/PolicePage')
    
class CollegePage(View):
    def get(self, request):
        obj = CollegeTable.objects.all()
        return render(request, 'administration/viewcollege.html', {'val': obj})

class CounsellorPage(View):
    def get(self, request):
        obj=CounsellorTable.objects.all()
        return render(request, 'administration/viewcounsellor.html',{'val':obj})
class EmergencyPage(View):
    def get(self, request):
        obj=EmergencyTable.objects.all()
        return render(request, 'administration/viewemergency.html',{'val':obj})
    
class lawyerPage(View):
    def get(self, request):
        obj=LawyerTable.objects.all()
        return render(request, 'administration/viewlawyer.html',{'val':obj})
class PolicePage(View):
    def get(self, request):
        obj=PoliceTable.objects.all()
        return render(request, 'administration/viewpolice.html',{'val':obj})
class TeacherPage(View):
    def get(self, request):
        obj=TeacherTable.objects.all()
        return render(request, 'administration/viewteacher.html',{'val':obj})
class userPage(View):
    def get(self, request):
        obj=UserTable.objects.all()
        return render(request, 'administration/viewuser.html',{'val':obj})
    
class AddCollegePage(View):
    def get(self, request):
        return render(request, 'administration/addcollege.html')
    def post(self, request):
        c = CollegeForm(request.POST)
        if c.is_valid():
            c.save() 
            return redirect('/CollegePage')
        
class DeleteCollege(View):
    def get(self, request, id):
        c = CollegeTable.objects.get(id=id)
        c.delete()
        return redirect('/CollegePage')
    

class LogoutPage(View):
    def get(self, request):
        return HttpResponse('''<script>alert('logout successfully');window.location='/'</script>''')
    
# /////////////////////////////////    ///////////////////////////////////////
    
class CounsellorRegisterPage(View):
    def get(self, request):
        return render(request, 'cousellor/councereg.html')
    def post(slef, request):
        c = CounsellorForm(request.POST)
        if c.is_valid():
            reg = c.save(commit=False)
            s = LoginTable.objects.create(Username=reg.Email, Password = request.POST['password'], Status='Pending')
            reg.login_id = s
            reg.save()
            return redirect('/')
    
class MentalHealthSupportPage(View):
    def get(self, request):
        c = MentalHealthSupportTable.objects.filter(Counsellor_id__login_id__id = request.session['user_id'])
        return render(request, 'cousellor/mentalhealthsupport.html',{'c':c})   
    
class AcceptMental(View):
    def post(self,request,id):
        c= MentalHealthSupportTable.objects.get(id=id)
        c.status = "accepted"
        c.save()
        return redirect('/MentalHealthSupportPage')
    
        
class RejectMental(View):
    def post(self,request,id):
        c= MentalHealthSupportTable.objects.get(id=id)
        c.status = "rejected"
        c.save()
        return redirect('/MentalHealthSupportPage')
    

class ReplyView(View):
    def post(self, request, id):
        c = MentalHealthSupportTable.objects.get(id=id)
        d = ReplyForm(request.POST, instance=c)
        if d.is_valid():
            d.save()
            return redirect('/MentalHealthSupportPage')
    
class CounsellorHome(View):
    def get(self, request):
        c = CounsellorTable.objects.get(login_id__id = request.session['user_id'])
        return render(request, 'cousellor/Home.html',{'c':c})
    
class ChatScreen(View):
    def get(self, request, support_request_id):
        # Get the support request details
        support_request = get_object_or_404(MentalHealthSupportTable, id=support_request_id)

        context = {
            "support_request_id": support_request_id,
            "c": support_request   # So you can access name, age, etc in template
        }

        return render(request, "cousellor/chat.html", context)

    
from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator

    
from rest_framework.permissions import AllowAny
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import MentalChat, MentalHealthSupportTable

@method_decorator(csrf_exempt, name='dispatch')
class MentalChatAPIView(APIView):
    authentication_classes = []  
    permission_classes = [AllowAny]

    def get(self, request, support_request_id):
        support_request = get_object_or_404(MentalHealthSupportTable, id=support_request_id)
        
        messages = MentalChat.objects.filter(
            support_request=support_request
        ).order_by("timestamp")

        serializer = MentalChatSerializer(messages, many=True)
        return Response(serializer.data, status=200)

    def post(self, request, support_request_id):
        print('==============', request.data)
        support_request = get_object_or_404(MentalHealthSupportTable, id=support_request_id)

        sender = request.data.get("sender")
        message = request.data.get("message")

        chat = MentalChat.objects.create(
            support_request=support_request,
            sender=sender,
            message=message
        )

        return Response(MentalChatSerializer(chat).data, status=201)

    

class DeleteCollege(View):
    def get(self,request,id):
        c=CollegeTable.objects.get(id=id)
        c.delete()
        return redirect('/CollegePage')
    
class AcceptCounsellor(View):
    def get(self,request,id):
        c=CounsellorTable.objects.get(id=id)
        c.login_id.Status='Counsellor'
        c.login_id.save()
        return HttpResponse('''<script>alert('Counsellor is verified successfully!');window.location='/CounsellorPage'</script>''')
    
class RejectCounsellor(View):
    def get(self,request,id):
        c=CounsellorTable.objects.get(id=id)
        c.login_id.Status='Rejected'
        c.login_id.save()
        return HttpResponse('''<script>alert('Counsellor Rejected successfully!');window.location='/CounsellorPage'</script>''')
    

class AcceptLawyer(View):
    def get(self, request, id):
        c = LawyerTable.objects.get(id=id)
        c.login_id.Status = "Lawyer"
        c.login_id.save()
        return redirect('/lawyerPage')
    

class RejectLawyer(View):
    def get(self, request, id):
        c = LawyerTable.objects.get(id=id)
        c.login_id.Status = "Rejected"
        c.login_id.save()
        return redirect('/lawyerPage')


# //////////////////////////////////////////////////  API  //////////////////////////////

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.status import (
    HTTP_200_OK,
    HTTP_400_BAD_REQUEST,
    HTTP_401_UNAUTHORIZED
)

class LoginPage(APIView):
    def post(self, request):
        print("#####################")
        response_dict = {}

        username = request.data.get("username")
        password = request.data.get("password")
        print("$$$$$$$$$$$$$$",username)
        print("$$$$$$$$$$$$$$",password)

        if not username or not password:
            response_dict["message"] = "failed"
            return Response(response_dict, status=HTTP_400_BAD_REQUEST)
        
        t_user = LoginTable.objects.filter(Username=username, Password = password).first()
        print("$$$$$$$$$$$",t_user)
        
        if not t_user:
            response_dict["message"] = "failed"
            return Response(response_dict, status=HTTP_401_UNAUTHORIZED)
        
        else:
            response_dict["message"] = "success"
            response_dict["login_id"] = t_user.id
            response_dict["userrole"] = t_user.Status

            return Response(response_dict, status=HTTP_200_OK)

class UserReg(APIView):
    def post(self,request):
        print("###################", request.data)

        user_serial = UserSerializer(data=request.data)
        login_serial = LoginSerializer(data=request.data)

        data_valid = user_serial.is_valid()
        login_valid = login_serial.is_valid()

        if data_valid and login_valid:
            login_profile = login_serial.save(Status='USER')

            user_serial.save(login_id=login_profile)

            return Response(user_serial.data, status=status.HTTP_201_CREATED)
        
        return Response({
            'login_error': login_serial.errors if not login_valid else None,
            'user_error': user_serial.errors if not data_valid else None
            },status=status.HTTP_400_BAD_REQUEST) 
        

class ViewColleges(APIView):
    def get (self,request):
        c=CollegeTable.objects.all()
        serializer=CollegeSerializer(c,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)

class TeacherReg(APIView):
    def post(self,request):
        print("###################", request.data)

        teacher_Serializer = TeacherSerializer(data=request.data)
        login_serial = LoginSerializer(data=request.data)

        data_valid = teacher_Serializer.is_valid()
        login_valid = login_serial.is_valid()

        if data_valid and login_valid:
            login_profile = login_serial.save(Status='TEACHER')

            teacher_Serializer.save(login_id=login_profile)

            return Response(teacher_Serializer.data, status=status.HTTP_201_CREATED)
        
        return Response({
            'login_error': login_serial.errors if not login_valid else None,
            'teacher_error': teacher_Serializer.errors if not data_valid else None
            },status=status.HTTP_400_BAD_REQUEST)       

class AddEmergencyContact(APIView):

    def post(self, request, lid):
        print('======================', request.data)
        try:
            userid = UserTable.objects.get(login_id__id=lid)
        except UserTable.DoesNotExist:
            return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)

        cont = EmergencySerializer(data=request.data)
        if cont.is_valid():
            cont.save(USERID=userid)
            return Response(cont.data, status=HTTP_200_OK)
        else:
            # IMPORTANT: Always return a response
            return Response(cont.errors, status=HTTP_400_BAD_REQUEST)


    def delete(self, request, lid):
        try:
            c = EmergencyTable.objects.get(id=lid)
            c.delete()
            return Response({"message": "Deleted successfully"}, status=HTTP_200_OK)
        except EmergencyTable.DoesNotExist:
            return Response({"error": "Contact not found"}, status=status.HTTP_404_NOT_FOUND)
        
    def get(self, request, lid):
        c = EmergencyTable.objects.filter(USERID__login_id__id = lid)
        ser = EmergencySerializer(c, many=True)
        return Response(ser.data, status=HTTP_200_OK)
    
class FileComplaint(APIView):

    def get(self, request, lid):
        """Fetch all complaints filed by a user"""
        try:
            user = UserTable.objects.get(login_id__id=lid)
            complaints = ComplaintTable.objects.filter(USERID=user)
            serializer = ComplaintSerializer(complaints, many=True)

            return Response(serializer.data, status=HTTP_200_OK)
        except UserTable.DoesNotExist:
            return Response({"error": "User not found"}, status=HTTP_400_BAD_REQUEST)
 
    def post(self, request, lid):
        print('++++++++++++++++', request.data)

        try:
            user = UserTable.objects.get(login_id__id=lid)
        except UserTable.DoesNotExist:
            return Response({"error": "User not found"}, status=HTTP_400_BAD_REQUEST)

        serializer = ComplaintSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(USERID=user)
            return Response(serializer.data, status=HTTP_200_OK)

        return Response(serializer.errors, status=HTTP_400_BAD_REQUEST)


class ViewCounc(APIView):
    def get(self, request):
        c = CounsellorTable.objects.filter(login_id__Status = "Counsellor")
        ser = CounsellorSerializer(c, many=True)
        return Response(ser.data, status=HTTP_200_OK)
    

class BookCounsellor(APIView):
    def post(self, request, lid):
        print(request.data)
        c = UserTable.objects.get(login_id__id = lid)
        ser  = BookingSerializer(data=request.data)
        if ser.is_valid(): 
            ser.save(login_id=c, status="pending")
            return Response(ser.data, status=HTTP_200_OK)
        else:
            return Response(ser.errors, status=HTTP_400_BAD_REQUEST)
        
    def get(self,request,lid):
        c = MentalHealthSupportTable.objects.filter(login_id__login_id__id = lid)
        ser = BookingHsSerializer(c, many=True)
        return Response(ser.data, status=HTTP_200_OK)

class GetAllMobileNumbers(APIView):
    def get(self, request, lid):
        # --- Emergency Contacts (filtered by user) ---
        emergency_contacts = EmergencyTable.objects.filter(USERID__login_id__id=lid)
        emergency_numbers = [e.Phone_number for e in emergency_contacts]

        # --- Teacher contacts (all teachers) ---
        teacher_contacts = TeacherTable.objects.values_list('Phone_number', flat=True)

        # --- Police contacts (all police) ---
        police_contacts = PoliceTable.objects.values_list('Phone_number', flat=True)
        print('=======================', emergency_numbers)
        print('=======================', teacher_contacts)
        print('=======================', police_contacts)

        data = {
            "teacher_numbers": list(teacher_contacts),
            "police_numbers": list(police_contacts),
            "emergency_numbers": emergency_numbers,   
        }

        return Response(data, status=HTTP_200_OK)
    
from django.http import JsonResponse


class StudentsOfTeacherCollege(APIView):
    def get(self, request, lid):
        try:
            # Get teacher by login_id from URL param
            teacher = TeacherTable.objects.get(login_id__id=lid)

            # Fetch all students from the same college
            students = UserTable.objects.filter(College_id=teacher.College_id)

            # Prepare response data
            data = [
                {
                    "id": s.id,
                    "name": s.Name,
                    "phone": s.Phone_number,
                    "email": s.Email,
                    "gender": s.Gender,
                    "age": s.Age
                }
                for s in students
            ]

            return Response(
                {"status": True, "students": data},
                status=status.HTTP_200_OK
            )

        except TeacherTable.DoesNotExist:
            return Response(
                {"status": False, "message": "Teacher not found"},
                status=status.HTTP_404_NOT_FOUND
            )
        

class TeacherProfile(APIView):
    def get(self, request, lid):
        c = TeacherTable.objects.get(login_id__id = lid)
        teacher = TeacherSerializer(c)
        print("====================", teacher.data)
        return Response(teacher.data, status=HTTP_200_OK)
    

class LawyerReg(APIView):
    def post(self,request):
        print("###################", request.data)

        teacher_Serializer = LawyerSerializer(data=request.data)
        login_serial = LoginSerializer(data=request.data)

        data_valid = teacher_Serializer.is_valid()
        login_valid = login_serial.is_valid()

        if data_valid and login_valid:
            login_profile = login_serial.save(Status='LAWYER')

            teacher_Serializer.save(login_id=login_profile)

            return Response(teacher_Serializer.data, status=status.HTTP_201_CREATED)
        
        return Response({
            'login_error': login_serial.errors if not login_valid else None,
            'teacher_error': teacher_Serializer.errors if not data_valid else None
            },status=status.HTTP_400_BAD_REQUEST)       
    
class ViewComplaintAPI(APIView):
    def get(self, request):
        c = ComplaintTable.objects.all()
        ser = ComplaintSerializer(c, many=True)
        return Response(ser.data, status=HTTP_200_OK)
    

class SendComplaintReply(APIView):
    def post(self, request, cid):
        try:
            # Get the complaint by ID
            complaint = ComplaintTable.objects.get(id=cid)

            # Get reply text from API body
            reply_text = request.data.get("reply")

            if not reply_text:
                return Response(
                    {"status": False, "message": "Reply cannot be empty"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            # Update reply field
            complaint.Reply = reply_text
            complaint.save()

            return Response(
                {"status": True, "message": "Reply sent successfully"},
                status=status.HTTP_200_OK
            )

        except ComplaintTable.DoesNotExist:
            return Response(
                {"status": False, "message": "Complaint not found"},
                status=status.HTTP_404_NOT_FOUND
            )
        


class ChatToUser(models.Model):
    def post(self, request, lid):
        c = LawyerTable.objects.get(login_id__id = lid)
        ser = ChatSerializer(data=request.data)
        if ser.is_valid():
            ser.save(LAWYERID=c)
            return Response(ser.data, status=HTTP_200_OK)
        