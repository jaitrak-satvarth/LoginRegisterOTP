from django.core.mail import send_mail
from django.conf import settings
from datetime import timedelta
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import redirect
from django.views.generic import FormView, TemplateView
from django.utils.timezone import now
from datetime import timedelta
from .models import User
import random
from django.shortcuts import render
from rest_framework.views import APIView
from loginRegister.settings import EMAIL_HOST_USER

class HomePageView(TemplateView):
    template_name = 'home.html'
    def post(self, request, *args, **kwargs):
        email = request.POST.get('email')
        if not email:
            return render(request, 'home.html',{'error': 'Email is required'})
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return render(request, 'home.html',{'error': 'User not found'})
        otp = str(random.randint(100000, 999999))
        user.otp = otp
        user.created_at = now()
        user.save()
        # Send email
        send_mail(
            subject='Your OTP Code',
            message=f'Your OTP is: {otp}',
            from_email=EMAIL_HOST_USER,
            recipient_list=[email],
        )
        return render(request, 'home.html',{'message': 'OTP sent to email'})
        
class RegisterPageView(FormView):
    template_name = 'login.html'
    def post(self, request, *args, **kwargs):
        email = request.POST.get('email')
        otp = request.POST.get('otp')
        if not email or not otp:
            return render(request, 'home.html', {'error': 'Email and OTP are required'})
        try:
            user = User.objects.get(email=email, otp=otp)
        except User.DoesNotExist:
            return render(request, 'home.html', {'error': 'Invalid email or OTP'})
        if now() > user.created_at + timedelta(minutes=5):
            return render(request, 'home.html', {'error': 'OTP expired'})
        user.otp = ''
        user.save()
        return redirect('userdetail')
    def form_valid(self, form):
        user = form.save(commit=False)
        user.set_password(form.cleaned_data['password'])
        user.save()
        return super().form_valid(form)
        
class UserListView(TemplateView):
    template_name = 'userdetail.html'
