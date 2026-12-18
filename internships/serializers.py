# internships/serializers.py
from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import InternshipRequest

User = get_user_model()

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'email', 'role']

class InternshipRequestSerializer(serializers.ModelSerializer):
    student = StudentSerializer(read_only=True)

    class Meta:
        model = InternshipRequest
        fields = [
            'id', 'student', 'company_name', 'position',
            'start_date', 'end_date', 'status', 'created_at'
        ]
        read_only_fields = ['id', 'student', 'status', 'created_at']

    def validate(self, data):
        start_date = data.get('start_date', getattr(self.instance, 'start_date', None))
        end_date = data.get('end_date', getattr(self.instance, 'end_date', None))
        if start_date and end_date and start_date >= end_date:
            raise serializers.ValidationError({
                'end_date': 'end_date must be strictly later than start_date.'
            })
        return data
