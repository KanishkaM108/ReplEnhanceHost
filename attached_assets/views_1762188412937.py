from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .forms import ApplicantForm
from .models import Property, Applicant
from django.contrib.admin.views.decorators import staff_member_required

def home(request):
    return render(request, 'home.html')

def jobs_register(request):
    if request.method == 'POST':
        form = ApplicantForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('main:jobs_success')
    else:
        form = ApplicantForm()
    return render(request, 'jobs_register.html', {'form': form})

def jobs_success(request):
    return render(request, 'jobs_success.html')

def properties(request):
    props = Property.objects.all().order_by('-created_at')
    return render(request, 'properties.html', {'properties': props})

def property_detail(request, pk):
    prop = get_object_or_404(Property, pk=pk)
    return render(request, 'property_detail.html', {'property': prop})

# 🔒 Only staff/admin can access this page
@staff_member_required(login_url='/admin/login/')
def admin_applicants(request):
    applicants = Applicant.objects.all().order_by('-created_at')
    return render(request, 'admin_applicants.html', {'applicants': applicants})
