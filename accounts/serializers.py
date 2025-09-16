from rest_framework import serializers
from django.contrib.auth.models import User
# from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=("id", "username", "email")
        
class RegisterSerializer(serializers.ModelSerializer):
     class Meta:
        model=User
        fields=("username", "email", "password")

     def create(self, validated_data):
         user = User.objects.create_user(
            validated_data['username'],
            validated_data['email'],
            validated_data['password'],
         )
         return user
     
class LoginSerializer(serializers.Serializer):
    username = serializers.CharField(required=True)
    password = serializers.CharField(required=True, write_only=True)
    
    
# class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
#     def validate(self, attrs):
#         data = super().validate(attrs)

#         user = self.user
#         user_data = UserSerializer(user).data

#         return {
#             "success": True,
#             "message": "Login successful",
#             "data": {
#                 "tokens": {
#                     "refresh": data["refresh"],
#                     "access": data["access"],
#                 },
#                 "user": user_data,
#             },
#         }
        