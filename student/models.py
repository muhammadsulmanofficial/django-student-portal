from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator


def validate_pin_length(value):
    if len(str(value)) != 6:
        raise ValidationError('The PIN code must be exactly 6 digits.') # raise ka matlab ha Ruko! Error phenko, aagey mat barho 

# Hum ne yahan tuple of tuples is liye rakha hai kyun ke:
# 1. Tuple change nahi hota, choices fixed hoti hain
# 2. (value, label) ka jora saaf nazar aata hai
#    Pehla wala = database me save hoga, Doosra wala = user ko dikhega
# 3. List bhi chal jati hai lekin tuple zyada safe aur readable hai
STATE_CHOICES = (
    ('Andaman & Nicobar Islands', 'Andaman & Nicobar Islands'), # pehley wala value, doosrey wala label hai
    ('Andhra Pradesh', 'Andhra Pradesh'),
    ('Arunachal Pradesh', 'Arunachal Pradesh'),
    ('Assam', 'Assam'),
    ('Bihar', 'Bihar'),
    ('Chandigarh', 'Chandigarh'),
    ('Chhattisgarh', 'Chhattisgarh'),
    ('Dadra and Nagar', 'Dadra and Nagar'),
    ('Delhi', 'Delhi'),
    ('Goa', 'Goa'),
    ('Gujarat', 'Gujarat'),
    ('Haryana', 'Haryana'),
    ('Himachal Pradesh', 'Himachal Pradesh'),
    ('Jammu and Kashmir', 'Jammu and Kashmir'),
    ('Jharkhand', 'Jharkhand'),
    ('Karnataka', 'Karnataka'),
    ('Kerala', 'Kerala'),
    ('Ladakh', 'Ladakh'),
    ('Lakshadweep', 'Lakshadweep'),
    ('Madhya Pradesh', 'Madhya Pradesh'),
    ('Maharashtra', 'Maharashtra'),
    ('Manipur', 'Manipur'),
    ('Meghalaya', 'Meghalaya'),
    ('Mizoram', 'Mizoram'),
    ('Nagaland', 'Nagaland'),
    ('Odisha', 'Odisha'),
    ('Puducherry', 'Puducherry'),
    ('Punjab', 'Punjab'),
    ('Rajasthan', 'Rajasthan'),
    ('Sikkim', 'Sikkim'),
    ('Tamil Nadu', 'Tamil Nadu'),
    ('Telangana', 'Telangana'),
    ('Tripura', 'Tripura'),
    ('Uttar Pradesh', 'Uttar Pradesh'),
    ('Uttarakhand', 'Uttarakhand'),
    ('West Bengal', 'West Bengal'),
)


class Profile(models.Model):
    name = models.CharField(max_length=100)
    dob = models.DateField(auto_now=False, auto_now_add=False) # auto_now=False ka matlab Django khud date mat daalo, auto_now_add=False ka matlab Jab naya banda bane to bhi khud date mat daalo 
    gender = models.CharField(max_length=1)
    locality = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    pin = models.PositiveIntegerField(validators=[validate_pin_length]) # sirf positive number, minus wala number nai chaley ga
    state = models.CharField(choices=STATE_CHOICES, max_length=100)
    mobile = models.CharField(max_length=10, validators=[RegexValidator(regex=r'^\d{10}$')])
    email = models.EmailField(unique=True)
    job_city = models.CharField(max_length=50)
    # Database me sirf relative path save hota hai (e.g. 'profileimg/photo.jpg'), poori file nai.
    # Actual file MEDIA_ROOT folder me store hoti hai.
    profile_image = models.ImageField(upload_to='profileimg', blank=True) # upload_to='profileimg' File MEDIA_ROOT/profileimg/ folder me save hogi
    my_file = models.FileField(upload_to='doc', blank=True) # FileField Koi bhi file type accept karta hai (PDF, DOC, ZIP, etc.), upload_to='doc' MEDIA_ROOT/doc/ me save hogi

