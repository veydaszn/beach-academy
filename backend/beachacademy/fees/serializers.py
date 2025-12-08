from rest_framework import serializers
from .models import FeeStructure, StudentFee, Payment

class FeeStructureSerializer(serializers.ModelSerializer):
    class_name = serializers.CharField(source='class_assigned.name', read_only=True)
    total_fee = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = FeeStructure
        fields = ['id', 'class_assigned', 'class_name', 'tuition_fee', 'activity_fee',
                  'library_fee', 'sports_fee', 'other_fees', 'total_fee', 'description', 'effective_from']
        read_only_fields = ['id', 'effective_from']

class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = ['id', 'student_fee', 'amount', 'payment_method', 'payment_date', 'receipt_number', 'remarks', 'created_at']
        read_only_fields = ['id', 'created_at']

class StudentFeeSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source='student.user.get_full_name', read_only=True)
    outstanding_balance = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    payments = PaymentSerializer(many=True, read_only=True)

    class Meta:
        model = StudentFee
        fields = ['id', 'student', 'student_name', 'fee_type', 'amount', 'amount_paid',
                  'status', 'outstanding_balance', 'due_date', 'payments', 'created_at']
        read_only_fields = ['id', 'created_at']
