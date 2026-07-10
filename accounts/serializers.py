
from django.contrib.auth.models import User
from rest_framework import serializers
class RegisterSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True,min_length=8)
    class Meta:
        model=User
        fields=['id','username','email','password']
    def create(self,v):
        return User.objects.create_user(username=v['username'],email=v['email'],password=v['password'])
