from django.urls import path
from . import views

urlpatterns = [
    path('signup/', views.signup_view),
    path('login/', views.login_view),

    path('trains/add/', views.add_train_view),
    path('trains/search/', views.search_trains_view),
    path('logout/', views.logout_train_view),               
  
]
