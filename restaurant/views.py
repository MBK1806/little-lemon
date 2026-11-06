from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BookingForm
from .models import Menu


def home(request):
    return render(request, "index.html")


def about(request):
    return render(request, "about.html")


def book(request):
    form = BookingForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Your table is booked!")
        return redirect("restaurant:book")
    return render(request, "book.html", {"form": form})


def menu(request):
    return render(request, "menu.html", {"menu": Menu.objects.all()})


def menu_item(request, pk):
    item = get_object_or_404(Menu, pk=pk)
    return render(request, "menu_item.html", {"menu_item": item})