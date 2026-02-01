from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Device, UserDevice

# Registration View
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('device_list')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

# List of devices for sale
def device_list(request):
    devices = Device.objects.all()
    return render(request, 'devices/catalog.html', {'devices': devices})

# User's owned devices
@login_required
def dashboard(request):
    owned = UserDevice.objects.filter(user=request.user)
    return render(request, 'devices/dashboard.html', {'owned_devices': owned})

# Action: Buy a device
@login_required
def buy_device(request, device_id):
    device = get_object_or_404(Device, id=device_id)
    UserDevice.objects.create(user=request.user, device=device)
    return redirect('dashboard')

# Action: Toggle On/Off
@login_required
def toggle_device(request, user_device_id):
    user_device = get_object_or_404(UserDevice, id=user_device_id, user=request.user)
    user_device.is_on = not user_device.is_on
    user_device.save()
    return redirect('dashboard')
def landing_page(request):
    return render(request, 'base.html')

  