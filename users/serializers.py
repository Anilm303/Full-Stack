from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()

class UserSerializers(serializers.ModelSerializer):
    first_name = serializers.CharField(required=True)
    last_name = serializers.CharField(required=True)
    email = serializers.EmailField(required=True)
    password = serializers.CharField(write_only=True)
    password2 = serializers.CharField(write_only=True, required=True)
    class Meta:
        model = User
        fileds = ["first_name","last_name","emial","username","password","password2"]
        
        
# feild level validation : check uniwue email
def validate_email(self,value):
    if User.objects.filter(email=value).exists():
        raise serializers.ValidationError("Email already in use.")
    return value
    
    
# object- level validation: compare password and password2

def validate(self, data):
    if data['password'] != ['password2']:
        raise serializers.ValidationError("password didn't match.")
    return data

# create user with hashed password 
def create(self, validate_data):
    validate_data.pop('password2')
    
    user = User(
        username = validate_data['username'],
        email = validate_data['email'],
        first_name = validate_data['first_name'],
        last_name = validate_data['last_name'],
    )
    
    
    user.set_password(validate_data['password'])
    user.save()
    return user
    
    

   
