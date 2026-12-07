from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.views.decorators.http import require_POST
from .models import Destination, Postcard

# View to handle postcard submissions for a specific destination
@require_POST
def submit_postcard(request, destination_id):
    destination = get_object_or_404(Destination, id=destination_id)
    sender_name = request.POST.get('sender_name', '').strip()
    message = request.POST.get('message', '').strip()
    image = request.FILES.get('image')

    if not sender_name or not message:
        return JsonResponse({'ok': False, 'error': 'Name and message are required.'}, status=400)
    if len(message) > 280:
        return JsonResponse({'ok': False, 'error': 'Message must be 280 characters or fewer.'}, status=400)

    Postcard.objects.create(
        destination=destination,
        sender_name=sender_name,
        message=message,
        image=image,
        is_approved=False,
    )
    return JsonResponse({'ok': True, 'message': 'Postcard submitted! It will appear once approved.'})
