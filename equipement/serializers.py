from rest_framework import serializers
from deploiement.models import Instances 

class InstanceSerializer(serializers.ModelSerializer):

    class Meta:
        model = Instances
        fields = '__all__'


