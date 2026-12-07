from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.mail import send_mail
from django.core.validators import validate_email
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import ContactMessage

# View to handle sending contact messages
@require_POST
def send_contact(request):
    name = request.POST.get('sender_name', '').strip()
    email = request.POST.get('sender_email', '').strip()
    subject = request.POST.get('subject', '').strip()
    message = request.POST.get('message', '').strip()
    send_copy = request.POST.get('send_copy') == 'on'

    # Prevent sending messages with empty fields or invalid email addresses
    if not all([name, email, subject, message]):
        return JsonResponse({'ok': False, 'error': 'Please fill out all fields.'}, status=400)

    try:
        validate_email(email)
    except ValidationError:
        return JsonResponse({'ok': False, 'error': 'Please enter a valid email address.'}, status=400)

    # Save the contact message to the database
    ContactMessage.objects.create(
        sender_name=name,
        sender_email=email,
        subject=subject,
        message=message,
        send_copy=send_copy,
    )

    # Send message to portfolio owner
    send_mail(
        subject=f"[ProjectFolio Contact] {subject}",
        message=f"From: {name} <{email}>\n\n{message}",
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[settings.PORTFOLIO_OWNER_EMAIL],
        fail_silently=False,
    )

    # Send copy of message to visitor if requested
    if send_copy:
        send_mail(
            subject=f"Copy of your message: {subject}",
            message=f"Hi {name},\n\nThanks for reaching out via ProjectFolio! Here is a copy of your message:\n\n{message}",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[email],
            fail_silently=False,
        )

    return JsonResponse({'ok': True, 'message': 'Letter sent! Check your inbox for your copy.'})
