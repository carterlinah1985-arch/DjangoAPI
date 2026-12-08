from rest_framework import serializers

from .models import Student


class StudentSerializer(serializers.Serializer):
    name=serializers.CharField(max_length=100) #accept string inpur, validation happen automatically
    roll=serializers.IntegerField(min_value=1, max_value=100) #accepts integer only
    city=serializers.CharField(max_length=100)    

    def create(self,validated_data):
        return Student.objects.create(**validated_data)

    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.roll = validated_data.get('roll', instance.roll)
        instance.city = validated_data.get('city', instance.city)
        instance.save()
        return instance