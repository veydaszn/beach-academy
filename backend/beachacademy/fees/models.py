from django.db import models
from students.models import Student
from classes.models import Class

class FeeStructure(models.Model):
    class_assigned = models.OneToOneField(Class, on_delete=models.CASCADE, related_name='fee_structure')
    tuition_fee = models.DecimalField(max_digits=10, decimal_places=2)
    activity_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    library_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    sports_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    other_fees = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    description = models.TextField(blank=True)
    effective_from = models.DateField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['class_assigned']

    @property
    def total_fee(self):
        return (self.tuition_fee + self.activity_fee + self.library_fee + 
                self.sports_fee + self.other_fees)

    def __str__(self):
        return f"Fee Structure - {self.class_assigned.name}"

class StudentFee(models.Model):
    PAYMENT_STATUS = (
        ('pending', 'Pending'),
        ('partial', 'Partial'),
        ('paid', 'Paid'),
    )
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='student_fees')
    fee_type = models.CharField(max_length=100)  # Tuition, Activity, etc
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=PAYMENT_STATUS, default='pending')
    due_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['due_date']

    @property
    def outstanding_balance(self):
        return self.amount - self.amount_paid

    def __str__(self):
        return f"{self.student.user.get_full_name()} - {self.fee_type}"

class Payment(models.Model):
    PAYMENT_METHOD = (
        ('cash', 'Cash'),
        ('bank_transfer', 'Bank Transfer'),
        ('card', 'Card'),
        ('cheque', 'Cheque'),
    )
    student_fee = models.ForeignKey(StudentFee, on_delete=models.CASCADE, related_name='payments')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHOD)
    payment_date = models.DateField()
    receipt_number = models.CharField(max_length=50, unique=True)
    remarks = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-payment_date']

    def __str__(self):
        return f"Payment - {self.student_fee.student.user.get_full_name()}"
