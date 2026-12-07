from .models import Destination

# Context processor to provide all destinations and their approved postcards to templates
def travellog_context(request):
    destinations = Destination.objects.prefetch_related('photos', 'postcards').all()
    for dest in destinations:
        dest.approved_postcards = [pc for pc in dest.postcards.all() if pc.is_approved]
    return {'all_destinations': destinations}
