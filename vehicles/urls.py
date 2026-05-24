from rest_framework.routers import DefaultRouter
from .views import vehicleViewSet

router = DefaultRouter()

#Todas las rutas del CRUD
router.register(r'vehicles', vehicleViewSet) 

urlpatterns = router.urls