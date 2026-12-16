from django.shortcuts import render, redirect
from django.contrib import messages
from student.forms import ProfileForm
from student.models import Profile
from django.shortcuts import get_object_or_404

# Create your views here.
def home(request):
    candidates = Profile.objects.all()

    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES)

        if form.is_valid():
           form.save()
           messages.success(request, "Data successfully submitted!")
           return redirect('home')
    else:
        form = ProfileForm()

    return render(request, 'student/home.html', {'form':form, 'candidates': candidates})


def candidate_detail(request, student_id):
    candidate = get_object_or_404(Profile, id=student_id)

    return render(request, 'student/candidate.html', {'candidate': candidate})