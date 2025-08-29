
from rest_framework import serializers
from .models import Patient

class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = '__all__'
        read_only_fields = ('created_by', 'created_at', 'updated_at')
    
    def validate_contact_number(self, value):
        if not value.isdigit():
            raise serializers.ValidationError("Contact number should contain only digits.")
        return value