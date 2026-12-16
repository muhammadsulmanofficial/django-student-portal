from django import forms
from student.models import Profile

JOB_CITY_CHOICES = (
    ('Delhi', 'Delhi'),
    ('Mumbai', 'Mumbai'),
    ('Bangalore', 'Bangalore'), 
    ('Chennai', 'Chennai'),
    ('Kolkata', 'Kolkata'),
    ('Hyderabad', 'Hyderabad'),
    ('Pune', 'Pune'),
    ('Ahmedabad', 'Ahmedabad'),
    ('Jaipur', 'Jaipur'),
    ('Lucknow', 'Lucknow'),
)

GENDER_CHOICES = (
    ('M', 'Male'),
    ('F', 'Female'),
    ('O', 'Other'),
)


class ProfileForm(forms.ModelForm):
    # field definitions meta ki bahir
    gender = forms.ChoiceField( 
        choices=GENDER_CHOICES,
        widget=forms.RadioSelect(),
        error_messages = {
            'required': 'Gender is required'
        }
    ) # is say model form ka deafault CharField ovveride ho gaya. Ab form mein textbox ki jagah radio buttons dikhenge.
    
    job_city = forms.MultipleChoiceField(
        choices=JOB_CITY_CHOICES,
        widget=forms.CheckboxSelectMultiple(),
        label='Preferred Job Cities',
        help_text='Select one or more cities where you prefer to work.',
        error_messages={
            'required': 'Job City is required'
        }
    ) 

    class Meta: # configuration meta ki andar
        model = Profile
        fields = ['id','name','dob','gender','locality','city','pin',
        'state','mobile','email','job_city','profile_image','my_file']
        labels = {
            'name': 'Full Name',
            'dob': 'Date of Birth',
            'pin': 'Pin Code',
            'mobile': 'Mobile Number'
        }
        help_texts = {
            'pin': 'Enter 6 digit pin code',
            'mobile': 'Enter 10 digit mobile number',
            'profile_image': 'Optional: Upload a profile image',
            'my_file': 'Optional: Attach any additional document (PDF, DOCX, etc.)'
        }
        widgets = {
            'name': forms.TextInput(attrs={'class':'form-control','placeholder':'Full Name'}),
            'dob': forms.DateInput(attrs={'class':'form-control', 'type':'date', 'id':'datepicker'}),
            'gender': forms.RadioSelect,
            'locality': forms.TextInput(attrs={'class':'form-control','placeholder':'Write your area name'}),
            'city': forms.TextInput(attrs={'class':'form-control','placeholder':'City'}),
            'pin': forms.NumberInput(attrs={'class':'form-control','placeholder':'6-digit PIN code'}),
            'state': forms.Select(attrs={'class':'form-select'}),
            'mobile': forms.TextInput(attrs={'class':'form-control','placeholder':'10-digit mobile number'}),
            'email': forms.EmailInput(attrs={'class':'form-control', 'placeholder':'Email address'}),
            # 'job_city': forms.TextInput(attrs={'class':'form-control','placeholder':'Job City'}),
            'profile_image': forms.ClearableFileInput(attrs={'class':'form-control'}),
            'my_file': forms.ClearableFileInput(attrs={'class':'form-control'})
        }
        error_messages = {
            'name': {
                'required': 'Name is required'
            },
            'dob': {
                'required': 'Date Of Birth is required'
            },
            'locality': {
                'required': 'Locality is required'
            },
            'city': {
                'required': 'City is required'
            },
            'pin': {
                'required': 'PIN Code is required'
            },
            'state': {
                'required': 'State is required'
            },
            'mobile': {
                'required': 'Mobile no. is required'
            },
            'email': {
                'required': 'Email is required'
            },
        }