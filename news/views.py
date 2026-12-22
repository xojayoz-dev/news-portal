from rest_framework import viewsets

from .models import Category, Comment, News
from .permissions import IsOwnerOrStaffOrReadOnly, IsStaffOrReadOnly
from .serializers import CategorySerializer, CommentSerializer, NewsSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsStaffOrReadOnly]


class NewsViewSet(viewsets.ModelViewSet):
    queryset = News.objects.select_related("category", "author").all()
    serializer_class = NewsSerializer
    permission_classes = [IsStaffOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.select_related("news", "author").all()
    serializer_class = CommentSerializer
    permission_classes = [IsOwnerOrStaffOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
