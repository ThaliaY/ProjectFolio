from .models import Destination

def travellog_context(request):
    destinations = Destination.objects.prefetch_related('photos', 'postcards').all()
    for dest in destinations:
        dest.approved_postcards = dest.postcards.filter(is_approved=True)
    return {'all_destinations': destinations}
