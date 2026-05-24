from rest_framework import serializers
from .models import User

class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 
            'username',
            'password',
            'role',
        ]
        extra_kwargs = {
            'password' : {'write_only' : True}
        }
        
        #hasheo automatico de password por DJANGO
    def create(self, validated_data):
        user = User.objects.create_user(
            username = validated_data['username'],
            password = validated_data['password'],
            role = validated_data.get('role','VIEWER'),
            )
        return user