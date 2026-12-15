from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.views import LoginView
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.db.models import Sum
from .forms import RegisterForm, DonationForm, BloodRequestForm
from .models import Profile, Donation, BloodRequest, BLOOD_GROUPS

def home(request):
    stock = {}
    for code, label in BLOOD_GROUPS:
        donated = Donation.objects.filter(blood_group=code, verified=True).aggregate(total=Sum("units"))["total"] or 0
        used = BloodRequest.objects.filter(blood_group=code, status__in=["APPROVED", "FULFILLED"]).aggregate(total=Sum("units"))["total"] or 0
        stock[code] = max(donated - used, 0)
    return render(request, "bank/home.html", {"stock": stock})

def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Your account has been created.")
            return redirect("dashboard")
    else:
        form = RegisterForm()
    return render(request, "bank/form_page.html", {"form": form, "heading": "Create an account"})

@login_required
def dashboard(request):
    profile = get_object_or_404(Profile, user=request.user)
    if profile.role == "DONOR":
        donations = Donation.objects.filter(donor=request.user).order_by("-donated_on")
        return render(request, "bank/donor_dashboard.html", {"profile": profile, "donations": donations})
    requests = BloodRequest.objects.filter(patient=request.user).order_by("-created_at")
    return render(request, "bank/patient_dashboard.html", {"profile": profile, "requests": requests})

@login_required
def donate(request):
    profile = get_object_or_404(Profile, user=request.user, role="DONOR")
    if request.method == "POST":
        form = DonationForm(request.POST)
        if form.is_valid():
            donation = form.save(commit=False)
            donation.donor = request.user
            donation.save()
            messages.success(request, "Donation record submitted. It will count in stock after admin verification.")
            return redirect("dashboard")
    else:
        form = DonationForm(initial={"blood_group": profile.blood_group})
    return render(request, "bank/form_page.html", {"form": form, "heading": "Record a blood donation"})

@login_required
def make_request(request):
    get_object_or_404(Profile, user=request.user, role="PATIENT")
    if request.method == "POST":
        form = BloodRequestForm(request.POST)
        if form.is_valid():
            blood_request = form.save(commit=False)
            blood_request.patient = request.user
            blood_request.save()
            messages.success(request, "Blood request submitted successfully.")
            return redirect("dashboard")
    else:
        form = BloodRequestForm()
    return render(request, "bank/form_page.html", {"form": form, "heading": "Request blood"})

def staff_required(user):
    return user.is_authenticated and user.is_staff

@login_required
@user_passes_test(staff_required)
def manage_requests(request):
    items = BloodRequest.objects.select_related("patient").order_by("-created_at")
    return render(request, "bank/manage_requests.html", {"items": items})

@login_required
@user_passes_test(staff_required)
def update_request(request, pk, status):
    item = get_object_or_404(BloodRequest, pk=pk)
    if status not in ["APPROVED", "REJECTED", "FULFILLED"]:
        messages.error(request, "Invalid status.")
    elif status in ["APPROVED", "FULFILLED"]:
        donated = Donation.objects.filter(blood_group=item.blood_group, verified=True).aggregate(total=Sum("units"))["total"] or 0
        used = BloodRequest.objects.filter(blood_group=item.blood_group, status__in=["APPROVED", "FULFILLED"]).exclude(pk=item.pk).aggregate(total=Sum("units"))["total"] or 0
        if donated - used < item.units:
            messages.error(request, "Not enough verified stock for this request.")
        else:
            item.status = status
            item.reviewed_at = timezone.now()
            item.save()
            messages.success(request, f"Request marked {status.lower()}.")
    else:
        item.status = status
        item.reviewed_at = timezone.now()
        item.save()
        messages.success(request, f"Request marked {status.lower()}.")
    return redirect("manage_requests")
