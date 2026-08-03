from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.Home.as_view()),
    path('createcategory/', views.CreateCategory.as_view()),
    path('createmeal/', views.CreateMeal.as_view()),
    path('editcategory/<int:categoryId>/', views.RetrieveUpdateDestroyCategory.as_view()),
    path('editmeal/<int:mealId>/', views.RetrieveUpdateDestroyMeal.as_view()),
    path('getcategories/', views.GetCategories.as_view()),
    path('getmeals/<int:categoryId>/', views.GetMeals.as_view()),
    path('changepassword/', views.ChangePassword.as_view()),
    path('login/', views.LogIn.as_view()),
]