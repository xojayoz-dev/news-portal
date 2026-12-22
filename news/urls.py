from rest_framework.routers import DefaultRouter

from .views import CategoryViewSet, CommentViewSet, NewsViewSet

router = DefaultRouter()
router.register("categories", CategoryViewSet, basename="category")
router.register("news", NewsViewSet, basename="news")
router.register("comments", CommentViewSet, basename="comment")

urlpatterns = router.urls
