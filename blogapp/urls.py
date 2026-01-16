from django.urls import path
from django.urls import path
from .views import (
    post_list,
    post_detail,
    signup,
    login_view,
    logout_view
)

urlpatterns = [
    path('posts/', post_list, name='post-list'),
    path('post/<int:pk>/', post_detail, name='post-detail'),
    path('signup/', signup),
    path('login/', login_view),
    path('logout/', logout_view),
]
