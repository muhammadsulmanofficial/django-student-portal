from django.contrib import admin
from student.models import Profile

# Register your models here.
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'mobile', 'city', 'state', 'job_city')
    search_fields = ('name', 'email', 'mobile')