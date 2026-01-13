from django.urls import path
from . import views
urlpatterns = [
    path('',views.home,name='home'),#need change
    
    path('signup/',views.signup,name='signup'),
    path('login/',views.user_login,name='login'),
    path('logout/',views.user_logout,name='logout'),
    
    path('create',views.create_book,name='create_book'),
    path('list/',views.list_books,name='list_books'),
    path('edit_post/<int:pk>/',views.edit_book,name='edit_book'),
    path('delete/<int:pk>/',views.delete_book,name='delete_book'),
    
]
