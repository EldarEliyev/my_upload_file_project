from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ClothingForm
from .models import Clothing


def upload_view(request):
    if request.method == "POST":
        form = ClothingForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Item added to catalog successfully.")
            return redirect("upload_clothing")
        # form stays populated with errors — fall through to render below
    else:
        form = ClothingForm()

    clothes = Clothing.objects.all().order_by('-created_at')
    return render(request, 'upload_clothing.html', {'form': form, 'clothes': clothes})