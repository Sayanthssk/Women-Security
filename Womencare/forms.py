from django.forms import ModelForm

from Womencare.models import *

class PoliceForm(ModelForm):
    class Meta:
        model = PoliceTable
        fields = '__all__'

class CollegeForm(ModelForm):
    class Meta:
        model = CollegeTable
        fields = '__all__'

class CounsellorForm(ModelForm):
    class Meta:
        model = CounsellorTable
        fields = '__all__'

class ReplyForm(ModelForm):
    class Meta:
        model = MentalHealthSupportTable
        fields = ['reply']