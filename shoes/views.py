from django.http import HttpResponse, JsonResponse
from rest_framework.viewsets import ModelViewSet
from .models import Shoe
from .serializer import ShoeSerializer
from rest_framework.decorators import api_view
from rest_framework.decorators import permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.permissions import IsAdminUser
from django.contrib.auth import authenticate, login
from django.http import HttpResponse
from django.middleware.csrf import get_token
from django.views.decorators.http import require_POST
from rest_framework.permissions import IsAuthenticatedOrReadOnly
class ShoeViewSet(ModelViewSet):
    queryset = Shoe.objects.all()
    serializer_class = ShoeSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
# @api_view(['GET'])
# def get_shoes(request):
#     shoes = Shoe.objects.all()
#     serializer = ShoeSerializer(shoes, many=True)
#     return Response(serializer.data)

    
# @api_view(['PUT'])
# @permission_classes([IsAuthenticatedOrReadOnly])
# def update_shoe(request, pk):
#     try:
#         shoe = Shoe.objects.get(pk=pk)
#     except Shoe.DoesNotExist:
#         return Response({'error': 'Shoe not found'},
#             status=404)

#     serializer = ShoeSerializer(shoe, data=request.data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data)
#     return Response(serializer.errors, status=400)


# @api_view(['DELETE'])
# @permission_classes([IsAdminUser])
# def delete_shoe(request, pk):
#     try:
#         shoe = Shoe.objects.get(pk=pk)
#     except Shoe.DoesNotExist:
#         return Response({'error': 'Shoe not found'}, status=404)

#     shoe.delete()
#     return Response(status=204)


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return HttpResponse('Login successful!')

        return HttpResponse('Invalid credentials', status=401)

    csrf_token = get_token(request)

    return HttpResponse(f"""
    <html>
        <body>
            <h1>Login</h1>
            <form method="post">
                <input type="hidden" name="csrfmiddlewaretoken" value="{csrf_token}">
                <input type="text" name="username" placeholder="Username" required>
                <br><br>
                <input type="password" name="password" placeholder="Password" required>
                <br><br>
                <button type="submit">Login</button>
            </form>
        </body>
    </html>
    """)
