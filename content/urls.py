from django.urls import path

from .views import HomePageView, PageView, ArticleView, ApplicationView

app_name = "content"

urlpatterns = [
    path('', HomePageView.as_view(), name='home'),
    path('application/', ApplicationView.as_view(), name='application'),
    path('<slug:slug>/', PageView.as_view(), name='page'),
    path('articles/<slug:slug>/', ArticleView.as_view(), name='article'),
]