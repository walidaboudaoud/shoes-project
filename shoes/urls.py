
from django.db import router
from django.urls import include, path
# from .views import get_shoes,login_view,update_shoe,delete_shoe 
from rest_framework.routers import DefaultRouter
from .views import  login_view
from .views import ShoeViewSet

urlpatterns = [
#    path('shoes/', get_shoes, name='get_shoes'),
  
#     path('shoes/<int:pk>/', update_shoe, name='update_shoe'),
#     path('shoes/<int:pk>/delete/', delete_shoe, name='delete_shoe'),
     path('login/', login_view, name='login'),
    
 ]  
router = DefaultRouter()
router.register('shoes',ShoeViewSet,)
urlpatterns = router.urls

