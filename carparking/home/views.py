from django.shortcuts import render,HttpResponse,redirect
from .models import *
from django.db.models import Q
from django.contrib import messages
from django.contrib.auth import authenticate
from django.core.files.storage import FileSystemStorage
from datetime import date,datetime,timedelta
from django.contrib.auth import logout
from django.utils.timezone import now

# Create your views here.




def index(request):
    return render(request,'index.html')


def user_login(request):
    return render(request,'login.html')


def user_registration(request):
    return render(request,'user_registration.html')


def login_action(request):
    u = request.POST.get("username")
    p = request.POST.get("password")

    obj = authenticate(username=u, password=p)
    
    if obj is not None:
        if obj.is_superuser:
            request.session['aname'] = u
            request.session['slogid'] = obj.id
            return redirect('admin_home')
        else:
            messages.add_message(request, messages.INFO, 'Invalid User.')
            return redirect('user_login')
    else:
        try:
            obj1 = Login.objects.get(username=u)
            
            if obj1.password == p: 
                request.session['uname'] = u
                request.session['slogid'] = obj1.login_id
                return redirect('user_home')  

            else:
                messages.add_message(request, messages.INFO, 'Invalid credentials.')
                return redirect('user_login')

        except Login.DoesNotExist:
            messages.add_message(request, messages.INFO, 'Invalid username or password.')
            return redirect('user_login')




from django.contrib.auth.hashers import make_password

def user_action(request):
    if request.method == 'POST':
        username = request.POST.get("username")
        
        username_exists = Login.objects.filter(username=username).exists()

        if username_exists:
            messages.add_message(request, messages.INFO, 'Username already exists. Registration failed.')
            return redirect('user_registration')
        else:
            password = request.POST.get("password")

            # hashed_password = make_password(password) # Securely hash the password
            # tbl1 = Login(username=username, password=hashed_password, status="Approved") 
             
            tbl1 = Login(username=username, password=password, status="Approved")  
            tbl1.save()
            obj = Login.objects.get(username=username)

            u = UserRegister(
                login=obj,
                Name=request.POST.get("Name"),
                phone_number=request.POST.get("phone"),
                Email=request.POST.get("Email"),
                Address=request.POST.get("Address")
            )
            u.save()
            messages.add_message(request, messages.INFO, 'Registered successfully.')
            return redirect('user_registration')
    else:
        return render(request, 'user_registration.html')
    

def admin_home(request):
    if 'aname' in request.session:
     return render(request,'Master/index.html')
    else:
      return redirect('user_login')
       
    
    
def admin_logout(request):
    logout(request)
    request.session.delete()
    return redirect('user_login')


def user_home(request):
    if 'uname' in request.session:
     data=UserRegister.objects.get(login_id= request.session['slogid'])
     request.session['user_id']=data.user_id
     return render(request,'user/index.html')
    else:
      return redirect('user_login')   
    
def user_logout(request):
    logout(request)
    request.session.delete()
    return redirect('user_login')



    


 
def feedback(request):
    if 'uname' not in request.session:
        return redirect('loginn_login')
    
    user = UserRegister.objects.get(login_id=request.session['slogid'])

    if request.method == 'POST':
        feedback_text = request.POST.get("feedback")
        if feedback_text:
            Feedback.objects.create(
                feedback=feedback_text,
                date=now(),
                user=user
            )
            messages.success(request, 'Submitted successfully')
            return redirect('feedback')
    data = Feedback.objects.filter(user=user)
    return render(request, 'user/feedback.html',{'data': data})

def reply_feedback(request):
    if 'aname' in request.session:
        if request.method == 'POST':
            fd_id = request.POST.get('fd_id')
            reply = request.POST.get('reply')
            
            Feedback.objects.filter(fd_id=fd_id).update(reply=reply)
            messages.success(request, 'Reply submitted successfully.')
            return redirect('reply_feedback') 
            
        else:
            data = Feedback.objects.all() 
            return render(request, 'master/feedback_view.html', {'data': data})
    else:
        return redirect('user_home')


def profile(request):
    if 'uname' not in request.session:
        return redirect('user_login')
    if request.method == 'POST':
        try:
            obj = UserRegister.objects.get(user_id=request.POST.get("user"))
            obj.Name = request.POST.get("Name")
            obj.Email = request.POST.get("Email")
            obj.phone_number = request.POST.get("phone_number")
            obj.Address = request.POST.get("Address")
            obj.save()
            messages.success(request, 'Updated successfully..')
            return redirect('profile')
        except UserRegister.DoesNotExist:
            messages.error(request, 'User not found')
            return redirect('profile')

    data = UserRegister.objects.get(user_id=request.session['user_id'])
    return render(request,'user/user_profile.html', {"data": data})


def manage_slots(request):
    if request.method == "POST":
        slot_number = request.POST.get("slot_number")
        location = request.POST.get("location")
        city = request.POST.get("city")
        is_available = request.POST.get("is_available") == "on"

        if ParkingSlot.objects.filter(slot_number=slot_number).exists():
            messages.error(request, "Slot number already exists!")
        else:
            ParkingSlot.objects.create(
                slot_number=slot_number,
                location=location,
                city=city,
                is_available=is_available
            )
            messages.success(request, "Parking slot added successfully!")

        return redirect("manage_slots")

    slots = ParkingSlot.objects.all().order_by("slot_number")
    return render(request, "master/manage_slots.html", {"slots": slots})


def edit_slot(request, slot_id):
    slot = ParkingSlot.objects.filter(id=slot_id).first()
    if not slot:
        messages.error(request, "Slot not found!")
        return redirect("manage_slots")

    if request.method == "POST":
        slot.slot_number = request.POST.get("slot_number")
        slot.location = request.POST.get("location")
        slot.city = request.POST.get("city")
        slot.is_available = request.POST.get("is_available") == "on"
        slot.save()
        messages.success(request, "Parking slot updated successfully!")
        return redirect("manage_slots")

    return render(request, "master/edit_slot.html", {"slot": slot})


def delete_slot(request, slot_id):
    slot = ParkingSlot.objects.filter(id=slot_id).first()
    if not slot:
        messages.error(request, "Slot not found!")
        return redirect("manage_slots")

    slot.delete()
    messages.success(request, "Parking slot deleted successfully!")
    return redirect("manage_slots")




from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import ParkingSlot, Booking



from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Booking

def admin_view(request):
    if "aname" not in request.session:
        messages.error(request, "Please login as admin.")
        return redirect("admin_login")

    # Pass all bookings
    bookings = Booking.objects.select_related('slot', 'user').all().order_by('-booking_time')
    return render(request, "master/admin_view.html", {"bookings": bookings})

def update_booking_status(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    if request.method == "POST":
        status = request.POST.get("status")
        if status in ["Pending", "Confirmed", "Cancelled"]:
            booking.status = status
            booking.save()
            messages.success(request, f"Booking status for {booking.user.Name} updated to {status}")
        else:
            messages.error(request, "Invalid status selected.")
    return redirect("admin_view")



# ---------------- User Views ----------------
from django.shortcuts import render
from .models import ParkingSlot, Booking

def view_slots(request):
    # Get all slots ordered by slot_number
    slots = ParkingSlot.objects.all().order_by("slot_number")
    
    for slot in slots:
        # If any booking is Confirmed or Pending, mark slot as unavailable
        if slot.booking_set.filter(status__in=['Confirmed', 'Pending']).exists():
            slot.is_available = False
        else:
            slot.is_available = True

        # Mark if there is a pending booking
        slot.pending_booking = slot.booking_set.filter(status='Pending').exists()
    
    return render(request, "user/view_slots.html", {"slots": slots})



def book_slot(request, slot_id):
    if "slogid" not in request.session:
        messages.error(request, "Please login first.")
        return redirect("user_login")

    slot = get_object_or_404(ParkingSlot, id=slot_id)
    if not slot.is_available:
        messages.error(request, "Sorry, this slot is already booked.")
        return redirect("view_slots")

    if request.method == "POST":
        login_id = request.session["slogid"]
        user = UserRegister.objects.get(login_id=login_id)

        Booking.objects.create(user=user, slot=slot, status='Confirmed')
        slot.is_available = False
        slot.save()
        messages.success(request, f"Slot {slot.slot_number} booked successfully!")
        return redirect("my_bookings")

    return render(request, "user/book_slot.html", {"slot": slot})


def my_bookings(request):
    if "slogid" not in request.session:
        messages.error(request, "Please login first.")
        return redirect("user_login")

    login_id = request.session["slogid"]
    user = UserRegister.objects.get(login_id=login_id)
    bookings = Booking.objects.filter(user=user).select_related("slot")
    return render(request, "user/my_bookings.html", {"bookings": bookings})











from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Booking
from datetime import datetime

def admin_confirmed_bookings(request):
    if "aname" not in request.session:
        messages.error(request, "Please login as admin.")
        return redirect("admin_login")

    # Only confirmed bookings
    bookings = Booking.objects.filter(status="Confirmed").select_related("user", "slot").order_by("slot__slot_number")
    
    # Add message for each booking based on time
    current_time = datetime.now().time()
    for booking in bookings:
        if booking.start_time and booking.end_time:
            if current_time < booking.start_time:
                start_dt = datetime.combine(datetime.today(), booking.start_time)
                now_dt = datetime.combine(datetime.today(), current_time)
                diff = start_dt - now_dt
                booking.time_left = int(diff.total_seconds() // 60)
                booking.message = f"{booking.time_left} minutes left to park"
            elif booking.start_time <= current_time <= booking.end_time:
                booking.time_left = 0
                booking.message = "Currently in parking slot"
            else:
                booking.time_left = -1
                booking.message = "Booking time has passed"
        else:
            booking.time_left = None
            booking.message = "Time not set"

    return render(request, "master/admin_parking_status.html", {"bookings": bookings})


def update_booking_time(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    if request.method == "POST":
        start_time = request.POST.get("start_time")
        end_time = request.POST.get("end_time")
        if start_time and end_time:
            booking.start_time = start_time
            booking.end_time = end_time
            booking.save()
            messages.success(request, f"Time updated for {booking.user.Name}")
        else:
            messages.error(request, "Please provide both start and end time.")
    return redirect("admin_confirmed_bookings")


from django.shortcuts import render
from .models import Booking
from datetime import datetime
from django.contrib import messages

def user_time(request):
    if "user_id" not in request.session:
        messages.error(request, "Please login to view your bookings.")
        return redirect("user_login")

    user_id = request.session["user_id"]

    # Filter confirmed bookings for this user where start_time and end_time are set
    bookings = Booking.objects.filter(
        user__user_id=user_id,
        status="Confirmed"
    ).exclude(start_time__isnull=True, end_time__isnull=True).select_related("slot").order_by("slot__slot_number")

    current_time = datetime.now().time()
    for booking in bookings:
        if current_time < booking.start_time:
            start_dt = datetime.combine(datetime.today(), booking.start_time)
            now_dt = datetime.combine(datetime.today(), current_time)
            diff = start_dt - now_dt
            booking.time_left = int(diff.total_seconds() // 60)
            booking.message = f"{booking.time_left} minutes left to park"
        elif booking.start_time <= current_time <= booking.end_time:
            booking.time_left = 0
            booking.message = "Currently in parking slot"
        else:
            booking.time_left = -1
            booking.message = "Booking time has passed"

    return render(request, "user/user_time.html", {"bookings": bookings})




def user_list(request):
    data = UserRegister.objects.all()
    return render(request, 'master/user_list.html', {'data': data})