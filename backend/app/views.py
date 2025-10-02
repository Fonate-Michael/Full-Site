from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import PortfolioImage
from .forms import PortfolioImageForm

# Create your views here.

def home(request):
    categories = [
        ("all", "All"),
        ("logos", "Brand Identity"),
        ("banners", "Banners"),
        ("flyers", "Flyers"),
        ("mockups", "Mockups"),
        ("bookcovers", "Book Covers"),
    ]
    images = PortfolioImage.objects.all()
    return render(request, "home.html", {"images": images, "categories": categories})


@login_required
def upload_image(request):
    if not request.user.is_superuser:
        # Authenticated but not allowed
        return render(request, "403.html", status=403)

    if request.method == "POST":
        form = PortfolioImageForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Image uploaded successfully!")
            return redirect("home")
    else:
        form = PortfolioImageForm()
    return render(request, "upload.html", {"form": form})


@login_required
def dashboard(request):
    if not request.user.is_superuser:
        return render(request, "403.html", status=403)

    images = PortfolioImage.objects.all()
    return render(request, "dashboard.html", {"images": images})


@login_required
def modify_image(request, image_id):
    if not request.user.is_superuser:
        return render(request, "403.html", status=403)

    try:
        image = PortfolioImage.objects.get(id=image_id)
    except PortfolioImage.DoesNotExist:
        messages.error(request, "Image not found.")
        return redirect("dashboard")

    if request.method == "POST":
        # Store the old image file path before updating
        old_image = image.image
        
        form = PortfolioImageForm(request.POST, request.FILES, instance=image)
        if form.is_valid():
            # Check if a new image was uploaded
            if 'image' in request.FILES:
                # Delete the old image file if it exists
                if old_image and old_image.name:
                    old_image.delete(save=False)
            
            form.save()
            messages.success(request, "Image updated successfully!")
            return redirect("dashboard")
    else:
        form = PortfolioImageForm(instance=image)
    return render(request, "upload.html", {"form": form, "edit_mode": True})


@login_required
def delete_image(request, image_id):
    if not request.user.is_superuser:
        return render(request, "403.html", status=403)

    try:
        image = PortfolioImage.objects.get(id=image_id)
    except PortfolioImage.DoesNotExist:
        messages.error(request, "Image not found.")
        return redirect("dashboard")

    if request.method == "POST":
        # Delete the physical file from the filesystem
        if image.image and image.image.name:
            image.image.delete(save=False)
        
        # Delete the database record
        image.delete()
        messages.success(request, "Image deleted successfully!")
        return redirect("dashboard")

    return render(request, "delete_confirm.html", {"image": image})
