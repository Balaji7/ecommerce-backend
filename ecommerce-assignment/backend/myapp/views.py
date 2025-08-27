from django.http import HttpResponse
f   rom rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

def home(request):
    return HttpResponse("Hello, Django is working! 🚀")

@api_view(['GET'])
@permission_classes([IsAuthenticated])

def protected_view(request):
    return Response({"message": f"Hello {request.user.username}, you are authenticated!"})
