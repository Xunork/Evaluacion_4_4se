from django.urls import path
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .api_views import ProductoViewSet

router = DefaultRouter()
router.register('productos', ProductoViewSet, basename='producto')

urlpatterns = [
    path('token/', TokenObtainPairView.as_view(), name='token_obtener'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refrescar'),
]

urlpatterns += router.urls
