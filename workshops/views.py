from django.utils import timezone
from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db import IntegrityError

from .models import Workshop, Profile, WorkshopProposal
from .forms import (
    SignupForm,
    ProfileForm,
    WorkshopForm,
    ProposalForm
)


def home(request):

    workshops = Workshop.objects.filter(
        session_date__gte=timezone.now()
    ).order_by("session_date")[:3]

    return render(
        request,
        "home.html",
        {"workshops": workshops}
    )


# SIGNUP
def signup_view(request):

    if request.method == "POST":

        form = SignupForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            user = form.save()

            Profile.objects.create(
                user=user,
                image=form.cleaned_data["profile_image"]
            )

            login(request, user)

            messages.success(
                request,
                "Registration successful!"
            )

            return redirect("workshop_list")

    else:
        form = SignupForm()

    return render(
        request,
        "signup.html",
        {"form": form}
    )


# LOGIN
def login_view(request):

    from django.contrib.auth import authenticate

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect("workshop_list")

        messages.error(
            request,
            "Invalid username or password."
        )

    return render(request, "login.html")


# PROFILE VIEW AND IMAGE UPDATE
@login_required
def profile_view(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == "POST":

        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Profile updated successfully."
            )

            return redirect("profile")

    else:
        form = ProfileForm(instance=profile)

    return render(
        request,
        "profile.html",
        {
            "profile": profile,
            "form": form
        }
    )


# WORKSHOP LIST + PAGINATION
def workshop_list(request):

    workshops = Workshop.objects.all().order_by(
        "session_date"
    )

    paginator = Paginator(workshops, 5)

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)

    return render(
        request,
        "workshop_list.html",
        {
            "page_obj": page_obj,
            "workshops": page_obj
        }
    )


# WORKSHOP DETAILS
def workshop_detail(request, pk):

    workshop = get_object_or_404(
        Workshop,
        pk=pk
    )

    return render(
        request,
        "workshop_detail.html",
        {"workshop": workshop}
    )


# CREATE WORKSHOP
@login_required
def workshop_create(request):

    if request.method == "POST":

        form = WorkshopForm(request.POST)

        if form.is_valid():

            workshop = form.save(commit=False)

            workshop.created_by = request.user

            workshop.save()

            messages.success(
                request,
                "Workshop created successfully."
            )

            return redirect("workshop_list")

    else:
        form = WorkshopForm()

    return render(
        request,
        "workshop_form.html",
        {
            "form": form,
            "title": "Create Workshop"
        }
    )


# UPDATE WORKSHOP
@login_required
def workshop_update(request, pk):

    workshop = get_object_or_404(
        Workshop,
        pk=pk
    )

    if not request.user.is_staff and workshop.created_by != request.user:
        messages.error(request, "You cannot edit this workshop.")
        return redirect("workshop_list")

    if request.method == "POST":

        form = WorkshopForm(
            request.POST,
            instance=workshop
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Workshop updated successfully."
            )

            return redirect(
                "workshop_detail",
                pk=workshop.pk
            )

    else:
        form = WorkshopForm(instance=workshop)

    return render(
        request,
        "workshop_form.html",
        {
            "form": form,
            "title": "Update Workshop"
        }
    )


# DELETE WORKSHOP
@login_required
def workshop_delete(request, pk):

    workshop = get_object_or_404(
        Workshop,
        pk=pk
    )

    if not request.user.is_staff and workshop.created_by != request.user:
        messages.error(request, "You cannot delete this workshop.")
        return redirect("workshop_list")

    if request.method == "POST":

        workshop.delete()

        messages.success(
            request,
            "Workshop deleted successfully."
        )

        return redirect("workshop_list")

    return render(
        request,
        "workshop_confirm_delete.html",
        {"workshop": workshop}
    )


# SUBMIT WORKSHOP PROPOSAL
@login_required
def proposal_create(request):

    if request.method == "POST":

        form = ProposalForm(request.POST)

        if form.is_valid():

            proposal = form.save(commit=False)

            proposal.user = request.user

            proposal.save()

            messages.success(
                request,
                "Workshop proposal submitted successfully."
            )

            return redirect("workshop_list")

    else:
        form = ProposalForm()

    return render(
        request,
        "proposal_form.html",
        {"form": form}
    )


# VIEW PROPOSALS (COORDINATOR)
@login_required
def proposal_list(request):

    if not request.user.is_staff:
        messages.error(request, "Coordinator access required.")
        return redirect("workshop_list")

    proposals = WorkshopProposal.objects.all().order_by(
        "-submitted_at"
    )

    return render(
        request,
        "proposal_form.html",
        {
            "form": None,
            "proposals": proposals
        }
    )