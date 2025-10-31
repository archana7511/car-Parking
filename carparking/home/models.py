from django.db import models
class Login(models.Model):
    login_id=models.AutoField(primary_key=True)
    username=models.CharField(max_length=50)
    password=models.TextField()
    status=models.CharField(max_length=50)
    class Meta:
        db_table='tbl_login'



class UserRegister(models.Model):
    user_id=models.AutoField(primary_key=True)
    login=models.ForeignKey(Login, on_delete=models.CASCADE)
    Name=models.CharField(max_length=50, null=True)
    phone_number=models.BigIntegerField(null=True)
    Email=models.CharField(max_length=50)
    Address=models.TextField()
    class Meta:
        db_table='tbl_user_register' 


class Feedback(models.Model):
    fd_id = models.AutoField(primary_key=True)
    user = models.ForeignKey(UserRegister, on_delete=models.CASCADE)
    date = models.DateTimeField(auto_now_add=True)
    feedback = models.TextField()
    reply = models.TextField(null=True, blank=True)

    class Meta:
        db_table = 'tbl_feedback'







class ParkingSlot(models.Model):
    
    slot_number = models.CharField(max_length=20, unique=True)  # e.g., A1, B2
    location = models.CharField(max_length=100, blank=True, null=True)
    city = models.CharField(max_length=50, blank=True, null=True)
    is_available = models.BooleanField(default=True)

    class Meta:
        db_table = "tbl_parking_slot"


class Booking(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Cancelled', 'Cancelled'),
    ]

    user = models.ForeignKey(UserRegister, on_delete=models.CASCADE)
    slot = models.ForeignKey(ParkingSlot, on_delete=models.CASCADE)
    booking_time = models.DateTimeField(auto_now_add=True)
    start_time = models.TimeField(blank=True, null=True)
    end_time = models.TimeField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')

    class Meta:
        db_table = "tbl_booking"

    def __str__(self):
        return f"{self.user.Name} -> {self.slot.slot_number} ({self.status})"

