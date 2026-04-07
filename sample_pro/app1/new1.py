from rest_framework import serializers

from.models import student

# class newone(serializers.Serializer):
#     roll = serializers.IntegerField()
#     name = serializers.CharField(max_length=40)
#     age = serializers.IntegerField()
#     mark = serializers.IntegerField()

class newone(serializers.ModelSerializer):
    class Meta:
        model=student
        fields='__all__'