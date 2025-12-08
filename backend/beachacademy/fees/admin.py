from django.contrib import admin
from .models import FeeStructure, StudentFee, Payment

@admin.register(FeeStructure)
class FeeStructureAdmin(admin.ModelAdmin):
    list_display = ['class_assigned', 'total_fee', 'effective_from']
    readonly_fields = ['effective_from']

@admin.register(StudentFee)
class StudentFeeAdmin(admin.ModelAdmin):
    list_display = ['student', 'fee_type', 'amount', 'amount_paid', 'status', 'due_date']
    list_filter = ['status', 'fee_type', 'due_date']
    search_fields = ['student__user__first_name']

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['student_fee', 'amount', 'payment_method', 'payment_date', 'receipt_number']
    list_filter = ['payment_method', 'payment_date']
    search_fields = ['receipt_number', 'student_fee__student__user__first_name']
