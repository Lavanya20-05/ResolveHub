
from rest_framework.routers import DefaultRouter
from .api_views import TicketViewSet


router = DefaultRouter()

router.register(
    'tickets',
    TicketViewSet,
    basename='ticket'
)

urlpatterns = router.urls
