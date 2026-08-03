from rest_framework.generics import ListAPIView , RetrieveUpdateDestroyAPIView , CreateAPIView
from .models import Category , Meal
from .serializers import CategorySerializer , MealSerializer, SimpleCategorySerializer, ChangePasswordSerializer
from rest_framework.permissions import IsAdminUser, AllowAny
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken


class Home(ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class CreateCategory(CreateAPIView):
    permission_classes = [IsAdminUser]
    serializer_class = CategorySerializer


class CreateMeal(CreateAPIView):
    permission_classes = [IsAdminUser]
    serializer_class = MealSerializer


class RetrieveUpdateDestroyCategory(RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAdminUser]
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    lookup_field = 'id'
    lookup_url_kwarg = 'categoryId'


class RetrieveUpdateDestroyMeal(RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAdminUser]
    queryset = Meal.objects.all()
    serializer_class = MealSerializer
    lookup_field = 'id'
    lookup_url_kwarg = 'mealId'


class LogIn(APIView):

    permission_classes = [AllowAny]
    
    def post(self, request):

        username = request.data.get('username')
        password = request.data.get('password')
        user = authenticate(username=username, password=password)
        if user is not None:
            token = RefreshToken.for_user(user)
            return Response({'token': str(token.access_token)}, status=status.HTTP_202_ACCEPTED)
        
        return Response({"message": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)
    

class GetCategories(ListAPIView):
    permission_classes = [IsAdminUser]
    queryset = Category.objects.all()
    serializer_class = SimpleCategorySerializer


class GetMeals(ListAPIView):
    permission_classes = [IsAdminUser]
    serializer_class = MealSerializer

    def get_queryset(self):

        categoryId = self.kwargs['categoryId']
        return Meal.objects.filter(category__id=categoryId)
    

class ChangePassword(APIView):
    permission_classes = [IsAdminUser]

    def post(self, request):
        serializer = ChangePasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = request.user

        if not user.check_password(serializer.validated_data['oldPassword']):
            return Response(
                {"oldPassword": ["Wrong password."]},
                status=status.HTTP_400_BAD_REQUEST
            )

        user.set_password(serializer.validated_data['newPassword'])
        user.save()

        return Response(
            {"detail": "Password updated successfully."},
            status=status.HTTP_200_OK
        )