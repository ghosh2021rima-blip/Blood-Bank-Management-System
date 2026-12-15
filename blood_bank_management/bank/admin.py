from django.contrib import admin
from .models import Profile, Donation, BloodRequest

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "role", "blood_group", "phone")
    list_filter = ("role", "blood_group")
    search_fields = ("user__username", "user__first_name", "phone")

@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ("donor", "blood_group", "units", "donated_on", "verified")
    list_filter = ("blood_group", "verified")
    actions = ["verify_donations"]

    @admin.action(description="Verify selected donations")
    def verify_donations(self, request, queryset):
        queryset.update(verified=True)

@admin.register(BloodRequest)
class BloodRequestAdmin(admin.ModelAdmin):
    list_display = ("patient", "blood_group", "units", "hospital", "needed_by", "status")
    list_filter = ("status", "blood_group")
    actions = ["approve_requests", "reject_requests"]

    @admin.action(description="Approve selected requests")
    def approve_requests(self, request, queryset):
        queryset.update(status="APPROVED")

    @admin.action(description="Reject selected requests")
    def reject_requests(self, request, queryset):
        queryset.update(status="REJECTED")
