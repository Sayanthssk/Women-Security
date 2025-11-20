
from django.contrib import admin
from django.urls import path

from Womencare.views import *

urlpatterns = [
#/////////////////////////////// ADMIN //////////////////////////////////

    path('', Login_Page.as_view(), name='LoginPage'),
    path('Admin_home',Admin_home.as_view(), name='Admin_home'),
    path('PoliceaddPage',PoliceaddPage.as_view(), name='PoliceaddPage'),
    path('CollegePage', CollegePage.as_view(), name='CollegePage'),
    path('CounsellorPage', CounsellorPage.as_view(), name='CounsellorPage'),
    path('EmergencyPage', EmergencyPage.as_view(), name='EmergencyPage'),
    path('lawyerPage', lawyerPage.as_view(), name='lawyerPage'),
    path('PolicePage', PolicePage.as_view(), name='PolicePage'),
    path('TeacherPage', TeacherPage.as_view(), name='TeacherPage'),
    path('userPage', userPage.as_view(), name='userPage'),
    path('AddCollegePage', AddCollegePage.as_view(), name='AddCollegePage'),
    path('DeleteCollege/<int:id>', DeleteCollege.as_view(), name='DeleteCollege'),
    path('AcceptCounsellor/<int:id>', AcceptCounsellor.as_view(),name='AcceptCounsellor'),
    path('RejectCounsellor/<int:id>', RejectCounsellor.as_view(),name='RejectCounsellor'),
    path('acceptlawyer/<int:id>', AcceptLawyer.as_view()),
    path('rejectlawyer/<int:id>', RejectLawyer.as_view()),
    path('deletepolice/<int:id>', DeletePolice.as_view()),
    path('deletecollege/<int:id>', DeleteCollege.as_view()),
    path('logout', LogoutPage.as_view()),
    

# //////////////////////////////// cousellor///////////////////////////////

   path('CounsellorRegisterPage', CounsellorRegisterPage.as_view(), name='CounsellorRegisterPage'),
   path('MentalHealthSupportPage', MentalHealthSupportPage.as_view(), name='MentalHealthSupportPage'),
   path('AcceptMental/<int:id>', AcceptMental.as_view(), name='AcceptMental'),
   path('RejectMental/<int:id>', RejectMental.as_view(), name='RejectMental'),
   path('replymental/<int:id>', ReplyView.as_view(), name='replymental'),
    path("chatpage/<int:support_request_id>/", ChatScreen.as_view(), name="chat_page"),
    path("chat/<int:support_request_id>/", MentalChatAPIView.as_view(), name="mental_chat"),



   path('counsellorhome', CounsellorHome.as_view(), name='counsellorhome'),

   # //////////////////////////////// Api///////////////////////////////

   path('LoginPage',LoginPage.as_view()),
   path('UserReg',UserReg.as_view(),name='UserReg'),
   path('TeacherReg',TeacherReg.as_view(),name='TeacherReg'),
   path('ViewColleges',ViewColleges.as_view(),name='ViewColleges'),
   path('contact/<int:lid>', AddEmergencyContact.as_view()),
   path('complaint/<int:lid>', FileComplaint.as_view()),
   path('counsellor', ViewCounc.as_view()),
   path('book/<int:lid>', BookCounsellor.as_view()),
   path('get-numbers/<int:lid>/', GetAllMobileNumbers.as_view()),
   path('students/<int:lid>', StudentsOfTeacherCollege.as_view()),
   path('profile/<int:lid>', TeacherProfile.as_view()),

   path('lawyerreg', LawyerReg.as_view()),
   path('viewcomplaint', ViewComplaintAPI.as_view()),
   path('reply/<int:cid>', SendComplaintReply.as_view()),
   path('chat/<int:cid>', ChatToUser.as_view()),




]
