from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter

from .models import FeeStructure, StudentFee, Payment
from .serializers import FeeStructureSerializer, StudentFeeSerializer, PaymentSerializer

class FeeStructureViewSet(viewsets.ModelViewSet):
    queryset = FeeStructure.objects.all()
    serializer_class = FeeStructureSerializer
    permission_classes = [IsAuthenticated]

    def check_permissions(self, request):
        if request.method in ['POST', 'PUT', 'PATCH', 'DELETE'] and request.user.role != 'admin':
            self.permission_denied(request)
        super().check_permissions(request)

class StudentFeeViewSet(viewsets.ModelViewSet):
    queryset = StudentFee.objects.all()
    serializer_class = StudentFeeSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['student', 'status', 'fee_type']
    ordering_fields = ['due_date', 'created_at']
    ordering = ['due_date']

    @action(detail=False, methods=['get'])
    def student_statement(self, request):
        """Get fee statement for a student"""
        student_id = request.query_params.get('student_id')
        if not student_id:
            return Response({'error': 'student_id required'}, status=status.HTTP_400_BAD_REQUEST)
        
        fees = StudentFee.objects.filter(student_id=student_id)
        serializer = self.get_serializer(fees, many=True)
        
        total_fees = sum([f.amount for f in fees])
        total_paid = sum([f.amount_paid for f in fees])
        outstanding = total_fees - total_paid
        
        return Response({
            'total_fees': float(total_fees),
            'total_paid': float(total_paid),
            'outstanding': float(outstanding),
            'fees': serializer.data
        })

    @action(detail=False, methods=['get'])
    def outstanding_balances(self, request):
        """Get students with outstanding fees"""
        fees = StudentFee.objects.filter(status__in=['pending', 'partial'])
        outstanding_data = {}
        for fee in fees:
            student_id = fee.student.id
            if student_id not in outstanding_data:
                outstanding_data[student_id] = {
                    'student_name': fee.student.user.get_full_name(),
                    'total_outstanding': 0
                }
            outstanding_data[student_id]['total_outstanding'] += fee.outstanding_balance
        
        return Response(outstanding_data)

class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['student_fee', 'payment_method', 'payment_date']
    ordering_fields = ['payment_date', 'created_at']
    ordering = ['-payment_date']

    def perform_create(self, serializer):
        payment = serializer.save()
        student_fee = payment.student_fee
        student_fee.amount_paid += payment.amount
        
        if student_fee.amount_paid >= student_fee.amount:
            student_fee.status = 'paid'
        elif student_fee.amount_paid > 0:
            student_fee.status = 'partial'
        student_fee.save()

    @action(detail=False, methods=['get'])
    def payment_report(self, request):
        """Get payment report for a period"""
        from datetime import datetime
        start_date = request.query_params.get('start_date')
        end_date = request.query_params.get('end_date')
        
        if start_date and end_date:
            payments = Payment.objects.filter(payment_date__range=[start_date, end_date])
            total_collected = sum([p.amount for p in payments])
            return Response({
                'total_payments': payments.count(),
                'total_amount': float(total_collected),
                'period': f"{start_date} to {end_date}"
            })
        return Response({'error': 'start_date and end_date required'}, status=status.HTTP_400_BAD_REQUEST)
