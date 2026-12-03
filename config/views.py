from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponse
from django.shortcuts import redirect, render


def login_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, "ចូលប្រព័ន្ធបានជោគជ័យ! សូមស្វាគមន៍។")
            return redirect("dashboard")
        messages.error(
            request,
            "ឈ្មោះអ្នកប្រើប្រាស់ ឬពាក្យសម្ងាត់មិនត្រឹមត្រូវ។ សូមព្យាយាមម្តងទៀត។",
        )

    return render(request, "login.html")


def logout_view(request):
    logout(request)
    messages.success(request, "អ្នកបានចាកចេញពីប្រព័ន្ធដោយជោគជ័យ។")
    return redirect("login")


def dashboard_view(request):
    if not request.user.is_authenticated:
        return redirect("login")
    return render(request, "dashboard.html")


def public_announcement_list(request):
    return HttpResponse("Public announcements page (placeholder).")


def official_self_update(request):
    return HttpResponse("Official self-update page (placeholder).")


def staff_register_verify(request):
    return HttpResponse("Staff registration page (placeholder).")
