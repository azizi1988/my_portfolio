from django.conf import settings

def language_processor(request):
    """Ajoute les langues et la langue courante au contexte"""
    current_language = request.LANGUAGE_CODE if hasattr(request, 'LANGUAGE_CODE') else 'fr'
    return {
        'current_language': current_language,
        'LANGUAGES': settings.LANGUAGES,
    }