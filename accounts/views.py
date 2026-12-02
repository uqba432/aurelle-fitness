
import secrets
from datetime import timedelta

from django.contrib import messages
from django.contrib.auth import get_user_model, login as auth_login, logout as auth_logout
from django.contrib.auth.hashers import make_password, check_password
from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.utils import timezone
from django.utils.http import url_has_allowed_host_and_scheme

from .forms import SignupForm, LoginForm
from .models import EmailOTP


User = get_user_model()


def signup(request):
    if request.user.is_authenticated:
        return redirect('/')

    if request.method == 'POST':
        form = SignupForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.is_active = False
            user.save()

            otp_code = str(secrets.randbelow(900000) + 100000)

            EmailOTP.objects.filter(user=user).delete()

            EmailOTP.objects.create(
                user=user,
                code_hash=make_password(otp_code),
                expires_at=timezone.now() + timedelta(minutes=10),
            )

            try:
                send_mail(
                    subject='Your Aurelle Fitness Verification Code',
                    message=(
                        f'Hello {user.first_name},\n\n'
                        f'Your Aurelle Fitness verification code is: {otp_code}\n\n'
                        'This code expires in 10 minutes.\n'
                        'If you did not create this account, please ignore this email.'
                    ),
                    from_email=None,
                    recipient_list=[user.email],
                    fail_silently=False,
                )

                request.session['pending_verification_user_id'] = user.id

                messages.success(
                    request,
                    'A 6-digit verification code has been sent to your email.'
                )

                return redirect('accounts:verify_email')

            except Exception:
                EmailOTP.objects.filter(user=user).delete()
                user.delete()

                messages.error(
                    request,
                    'We could not send the verification email. Please try again.'
                )

    else:
        form = SignupForm()

    return render(request, 'accounts/signup.html', {'form': form})


def verify_email(request):
    user_id = request.session.get('pending_verification_user_id')

    if not user_id:
        messages.error(request, 'Please sign up first.')
        return redirect('accounts:signup')

    user = User.objects.filter(
        id=user_id,
        is_active=False
    ).first()

    if not user:
        request.session.pop('pending_verification_user_id', None)
        messages.error(
            request,
            'Verification session expired. Please sign up again.'
        )
        return redirect('accounts:signup')

    otp = EmailOTP.objects.filter(user=user).order_by('-created_at').first()

    if request.method == 'POST':
        entered_code = request.POST.get('otp', '').strip()

        if not otp:
            messages.error(
                request,
                'No verification code found. Please sign up again.'
            )

        elif timezone.now() > otp.expires_at:
            otp.delete()
            messages.error(
                request,
                'Your code has expired. Please sign up again.'
            )

        elif otp.attempts >= 5:
            otp.delete()
            messages.error(
                request,
                'Too many incorrect attempts. Please sign up again.'
            )

        else:
            otp.attempts += 1
            otp.save(update_fields=['attempts'])

            if check_password(entered_code, otp.code_hash):
                user.is_active = True
                user.save(update_fields=['is_active'])

                otp.delete()

                request.session.pop(
                    'pending_verification_user_id',
                    None
                )

                messages.success(
                    request,
                    'Your email has been verified. You can now log in.'
                )

                return redirect('accounts:login')

            messages.error(
                request,
                'Incorrect verification code. Please try again.'
            )

    return render(
        request,
        'accounts/verify_email.html',
        {'email': user.email}
    )


def login_view(request):
    if request.user.is_authenticated:
        return redirect('/')

    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)

            messages.success(
                request,
                f'Welcome back, {user.first_name or user.username}!'
            )

            next_url = request.POST.get('next') or request.GET.get('next')

            if next_url and url_has_allowed_host_and_scheme(
                next_url,
                allowed_hosts={request.get_host()},
                require_https=request.is_secure(),
            ):
                return redirect(next_url)

            return redirect('/')

    else:
        form = LoginForm(request)

    return render(
        request,
        'accounts/login.html',
        {'form': form}
    )


def logout_view(request):
    if request.method == 'POST':
        auth_logout(request)
        messages.success(request, 'You have been logged out successfully.')

    return redirect('/')
