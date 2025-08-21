from django.shortcuts import render,redirect
from django.contrib import messages
# Create your views here.
from .models import*
from .forms import ChildForm
from adminapp.models import*
from teacherapp.models import*
from homeapp.models import*





import json
from django.http import JsonResponse
from datetime import date
from django.http import JsonResponse
from django.utils.timezone import now
import json
from datetime import date
from .models import child, entrolment, adminpayment
def add_child(request):
    parent_id = request.session.get('user_id')  # Get parent ID from session
    children = child.objects.filter(parent_id=parent_id)  # Fetch children of this parent
    
    if request.method == "POST":
        form = ChildForm(request.POST, request.FILES)
        if form.is_valid():
            new_child = form.save(commit=False)
            new_child.parent_id_id = parent_id
            new_child.save()
            return redirect('add_child')  # Reload the page to see updated child list
    else:
        form = ChildForm()
    
    return render(request, 'admission.html', {'form': form, 'children': children})

def parenthome(request): 
    return render(request,'parenthome.html')

def loadcourses(request):
    categories = category.objects.all()  # Fetch all categories
    return render(request, 'courses.html', {'categories': categories})
from django.shortcuts import render, get_object_or_404
def teachers_by_category(request, category_id):
    request.session['selectedcategory']= category_id
    category_obj = get_object_or_404(category, id=category_id)  # Get category object
    teachers = teacher.objects.filter(category=category_obj, status="approve")  # Get approved teachers

    teacher_list = []
    for i in teachers:
        fee = TeacherFee.objects.filter(teacher=i).first()  # Get teacher's fee
        teacher_list.append({
            'teacher': i,  # ✅ Fix: Use single teacher, not queryset
            'fee': fee.fee if fee else "N/A",
        })

    return render(request, 'teachers.html', {
        'teacher_list': teacher_list,
        'category': category_obj
    })


from math import radians, sin, cos, sqrt, atan2

# Haversine formula to calculate distance
def calculate_distance(lat1, lon1, lat2, lon2):
    R = 6371  # Earth radius in KM
    lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])

    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = sin(dlat / 2) ** 2 + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))
    
    return R * c  # Returns distance in KM

def nearest_teachers(request):
    lat = float(request.GET.get('lat', 0))
    lon = float(request.GET.get('lon', 0))

    teachers_with_distance = []

    for loc in TeacherLocation.objects.all():
        distance = calculate_distance(lat, lon, float(loc.latitude), float(loc.longitude))
        teachers_with_distance.append({
            'teacher': loc.teacher,
            'fee': TeacherFee.objects.filter(teacher=loc.teacher).first().fee if TeacherFee.objects.filter(teacher=loc.teacher).exists() else "N/A",
            'distance': round(distance, 2)  # Round distance to 2 decimal places
        })

    # Sort by nearest distance
    teachers_with_distance.sort(key=lambda x: x['distance'])

    return render(request, 'nearest_teachers.html', {'teacher_list': teachers_with_distance})



def join_course(request, teacher_id):
    parent_id = request.session.get('user_id')  # Get parent ID from session
    teacher_obj = get_object_or_404(teacher, id=teacher_id)  # Fetch teacher
    batches = batch.objects.filter(teacher=teacher_obj)  # Fetch batches of that teacher
    children = child.objects.filter(parent_id=parent_id)  # Fetch children of logged-in parent

    return render(request, 'coursejoin.html', {
        'batches': batches,
        'teacher': teacher_obj,
        'children': children  # Pass children data to template
    })




def batch_schedule(request, batch_id):
    schedules = batchschedule.objects.filter(batch_id=batch_id).select_related('day')
    return render(request, 'batch_schedule.html', {'schedules': schedules})




def join_batch(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            batch_id = data.get("batch_id")
            children_ids = data.get("children", [])

            if not batch_id or not children_ids:
                return JsonResponse({"success": False, "message": "Invalid data received."})

            # Get the batch and its teacher
            selected_batch = batch.objects.get(id=batch_id)
            teacher_obj = selected_batch.teacher  
            category_obj = teacher_obj.category  # Get category from the teacher

            enrolled_children = []
            already_enrolled_children = []

            for child_id in children_ids:
                child_obj = child.objects.get(id=child_id)

                # Check if the child is already enrolled in a batch under the same category
                if entrolment.objects.filter(child=child_obj, category=category_obj).exists():
                    already_enrolled_children.append(child_obj.name)
                    continue  # Skip enrollment for this child

                # Create enrollment entry
                enrollment_obj = entrolment.objects.create(
                    child=child_obj,
                    category=category_obj,
                    batch_id=selected_batch,
                    joiningdate=date.today(),
                    status="active"
                )
                enrolled_children.append(child_obj.name)

                # Save payment entry
                adminpayment.objects.create(
                    date=date.today(),
                    entrolment_id=enrollment_obj.id 
                )

            if enrolled_children and not already_enrolled_children:
                return JsonResponse({"success": True, "message": f"Successfully enrolled: {', '.join(enrolled_children)}"})

            elif already_enrolled_children and not enrolled_children:
                return JsonResponse({"success": False, "message": f"Already enrolled in this category: {', '.join(already_enrolled_children)}"})

            else:
                return JsonResponse({"success": True, "message": f"Enrolled: {', '.join(enrolled_children)}. But already enrolled: {', '.join(already_enrolled_children)}"})

        except batch.DoesNotExist:
            return JsonResponse({"success": False, "message": "Batch not found."})
        except child.DoesNotExist:
            return JsonResponse({"success": False, "message": "One or more children not found."})
        except Exception as e:
            return JsonResponse({"success": False, "message": str(e)})

    return JsonResponse({"success": False, "message": "Invalid request method."})


def delete_child(request, child_id):
    child_obj = get_object_or_404(child, id=child_id)
    
    # Check if the child exists in enrolment
    if entrolment.objects.filter(child=child_obj).exists():
        messages.error(request, "This child is enrolled and cannot be deleted.")
        return redirect('add_child')  # Change to your actual redirect page
    
    child_obj.delete()
    messages.success(request, "Child deleted successfully.")
    return redirect('add_child')  # Redirect to the appropriate page






def view_children(request):
    """Displays children of the logged-in parent."""
    parent_id = request.session.get('user_id')  # Ensure session stores user ID
    children = child.objects.filter(parent_id=parent_id)
    return render(request, 'view_children.html', {'children': children})

def get_child_batches(request, child_id):
    """Fetch enrolled batches for a child."""
    enrollments = entrolment.objects.filter(child_id=child_id).select_related('batch_id')
    batches = [{"id": e.batch_id.id, "name": e.batch_id.batchname} for e in enrollments]
    return JsonResponse(batches, safe=False)

def get_batch_schedule(request, batch_id):
    """Fetch schedule for a batch."""
   
    schedules = batchschedule.objects.filter(batch=batch_id).select_related('day')
    schedule_list = [{"day": s.day.dayname, "time_from": s.timefrom.strftime("%I:%M %p"), "time_to": s.timeto.strftime("%I:%M %p")} for s in schedules]
    return JsonResponse(schedule_list, safe=False)

def parent_studentprogress(request):
    parent_id = request.session.get('user_id')  # Get logged-in parent ID
    children = child.objects.filter(parent_id=parent_id)  # Fetch children

    return render(request, "parent_studentprogress.html", {"children": children})


def get_batches(request, child_id):
    """Fetch batches where the child is enrolled"""
    batches = entrolment.objects.filter(child_id=child_id).values("batch_id", "batch_id__batchname")
    batch_list = [{"id": b["batch_id"], "batchname": b["batch_id__batchname"]} for b in batches]

    return JsonResponse({"batches": batch_list})

def get_progress(request, child_id, batch_id):
    """Fetch progress records for the selected child and batch"""

    # Get progress records
    records = progress.objects.filter(child_id=child_id, batch_id=batch_id).order_by("date")

    # Get certificate issued status from entrolment
    try:
        enrollment = entrolment.objects.get(child_id=child_id, batch_id=batch_id)
        certificate_issued = enrollment.certificate_issued
    except entrolment.DoesNotExist:
        certificate_issued = False  # Or None if you prefer

    # Build progress list
    progress_list = [
        {
            "date": p.date.strftime("%Y-%m-%d"),
            "details": p.details,
            "score": p.score
        } for p in records
    ]

    return JsonResponse({
        "progress": progress_list,
        "certificate_issued": certificate_issued
    })

# payment



def payment_view(request):
    parent_id = request.session.get('user_id')  # Get logged-in parent ID

    if not parent_id:
        return render(request, 'error.html', {'message': 'Parent not logged in'})  # Handle no session case

    children = child.objects.filter(parent_id=parent_id)  # Get all children of the parent
    
    child_batches = []  # Store child details with batch info

    for c in children:
        enrollments = entrolment.objects.filter(child=c)  # Get enrollments for each child
        batch_data = []
        for e in enrollments:
            batch_data.append({'batch_id': e.batch_id.id, 'batchname': e.batch_id.batchname})
        child_batches.append({'child': c, 'batches': batch_data})  # Store data

    return render(request, 'payment.html', {'child_batches': child_batches})




from django.http import JsonResponse
from django.utils.timezone import now
from django.db.models import Sum

def get_payment_details(request, batch_id, child_id):
    try:
        print(f"Fetching details for batch_id: {batch_id}, child_id: {child_id}")  # Debugging print

        # Filter enrollments for the selected batch and child
        enrollments = entrolment.objects.filter(batch_id=batch_id, child_id=child_id).select_related('batch_id', 'batch_id__teacher', 'category')

        if not enrollments.exists():
            return JsonResponse({'error': 'No enrollments found for this child and batch'}, status=404)

        batch_info = []

        for enroll in enrollments:
            teacher = enroll.batch_id.teacher
            batch_name = enroll.batch_id.batchname
            joining_date = enroll.joiningdate
            category_name = enroll.category.category_name  # Fetch category name

            # Get teacher fee
            teacher_fee_obj = TeacherFee.objects.filter(teacher=teacher).first()
            if not teacher_fee_obj:
                continue  

            teacher_fee = float(teacher_fee_obj.fee)  # Convert to float for JSON compatibility

            # Calculate number of months from joining date to current date
            current_date = now().date()
            months_enrolled = (current_date.year - joining_date.year) * 12 + (current_date.month - joining_date.month) + 1

            # Calculate total expected amount
            total_expected = months_enrolled * teacher_fee

            # Get total amount paid
            total_paid = payment.objects.filter(entrolment=enroll).aggregate(Sum('amount'))['amount__sum'] or 0
            final_paid = 100 + total_paid
            # Calculate due amount
            due_amount = total_expected - final_paid

            batch_info.append({
                'child_name': enroll.child.name,
                'batch_name': batch_name,
                'teacher_name': teacher.name,
                'joining_date': joining_date.strftime('%Y-%m-%d'),  # Format date
                'category_name': category_name,  # Include category name
                'months_enrolled': months_enrolled,
                'teacher_fee': teacher_fee,
                'total_expected': float(total_expected),
                'total_paid': float(final_paid),
                'due_amount': float(due_amount)
            })

        return JsonResponse({'batch_info': batch_info})

    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)
    

def save_payment(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            batch_id = data.get("batch_id")
            child_id = data.get("child_id")
            amount = int(data.get("amount"))

            # Fetch the enrollment record
            enrollment = entrolment.objects.get(batch_id=batch_id, child_id=child_id)

            # Create a payment record
            payment.objects.create(
                entrolment=enrollment,
                amount=amount,
                date=date.today()
            )

            return JsonResponse({"status": "success", "message": "Payment recorded successfully!"})
        except entrolment.DoesNotExist:
            return JsonResponse({"status": "error", "message": "Enrollment record not found!"})
        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)})
    
    return JsonResponse({"status": "error", "message": "Invalid request method!"})





def child_profiles(request):
    parent_id = request.session.get('user_id')  # Get parent ID from session
    if not parent_id:
        messages.error(request, "Unauthorized access!")
        return redirect('parent_login')  # Redirect if no parent is logged in

    children = child.objects.filter(parent_id=parent_id)  # Get children of the logged-in parent
    child_ids_with_login = set(childlogin.objects.values_list('child_id', flat=True))  # Get children with login

    if request.method == 'POST':
        child_id = request.POST.get('child_id')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if child_id and email and password:
            if login.objects.filter(email=email).exists():
                messages.error(request, "This email is already registered. Try another email.")
                return redirect('child_profiles')

            if int(child_id) in child_ids_with_login:
                messages.warning(request, "This child already has a login account.")
                return redirect('child_profiles')

            try:
                # Create login entry
                login_instance = login.objects.create(
                    email=email,
                    password=password,  # Hashing the password
                    usertype='student'
                )

                # Create child login entry
                child_instance = child.objects.get(id=child_id)
                childlogin.objects.create(
                    child=child_instance,
                    login_id=login_instance
                )

                messages.success(request, "Child profile created successfully!")
                return redirect('child_profiles')

            except Exception as e:
                messages.error(request, f"An error occurred: {e}")
                return redirect('child_profiles')

        else:
            messages.error(request, "All fields are required.")

    return render(request, 'childprofile.html', {'children': children, 'child_ids_with_login': child_ids_with_login})




def update_parent_profile(request):
    parent_id = request.session.get('user_id')  # Get logged-in parent ID from session
    if not parent_id:
        messages.error(request, "Unauthorized access!")
        return redirect('parent_login')  # Redirect if no parent is logged in

    try:
        parent_instance = parent.objects.get(id=parent_id)
        login_instance = parent_instance.login_id  # Get corresponding login entry
        districts = district.objects.all()  # Fetch all districts

        if request.method == 'POST':
            parent_instance.name = request.POST.get('name')
            parent_instance.phone_number = request.POST.get('phone_number')
            parent_instance.occupation = request.POST.get('occupation')
            parent_instance.city = request.POST.get('city')

            district_id = request.POST.get('district')
            if district_id:
                parent_instance.district_id_id = district_id  # Assign the district ID
            else:
                messages.warning(request, "Please select a district.")

            new_password = request.POST.get('password')
            if new_password:
                login_instance.password = new_password
                login_instance.save()

            parent_instance.save()
            messages.success(request, "Profile updated successfully!")
            return redirect('update_parent_profile')

    except parent.DoesNotExist:
        messages.error(request, "Parent profile not found.")
        return redirect('parent_login')

    return render(request, 'parentprofileupdate.html', {
        'parent': parent_instance,
        'districts': districts  # Pass the list of districts
    })


#   childpart

def get_batch_schedules(request):
    batch_id = request.GET.get('batch_id')
    print(batch_id)
    today = now().date()  # Get today's date
    print(today)
    # Fetch today's class link if available
    today_class = shedule.objects.filter(batch=batch_id, date=today).first()
    class_link = today_class.links if today_class else None

    # Fetch batch schedule
    schedules = batchschedule.objects.filter(batch_id=batch_id).select_related('day')
    
    schedule_data = [
        {
            'day': schedule.day.dayname,  # Assuming 'dayname' is the field in 'days' model
            'timefrom': schedule.timefrom.strftime("%I:%M %p"),
            'timeto': schedule.timeto.strftime("%I:%M %p"),
        }
        for schedule in schedules
    ]

    return JsonResponse({
        'schedule': schedule_data,
        'class_link': class_link  # Include today's class link
    })
from django.db.models import Prefetch
def teacher_list(request):
    if 'user_id' not in request.session:
        return redirect('login')
    
    try:
        # Get parent using login_id from session (not id)
        parent_obj = parent.objects.get(id=request.session['user_id'])
        
        # Optimized query to get children with their active enrollments and batches
        children = child.objects.filter(parent_id=parent_obj).prefetch_related(
            Prefetch('entrolment_set',
                    queryset=entrolment.objects.filter(status='active').select_related('batch_id', 'batch_id__teacher'),
                    to_attr='active_enrollments')
        )
        
        # Collect unique teachers and prepare data
        teachers_seen = set()
        teacher_data = []
        
        for child_obj in children:
            for enrollment in child_obj.active_enrollments:
                teacher_obj = enrollment.batch_id.teacher
                
                if teacher_obj.id not in teachers_seen:
                    teachers_seen.add(teacher_obj.id)
                    
                    # Get existing review if any
                    review = TeacherReview.objects.filter(
                        teacher=teacher_obj,
                        parent=parent_obj
                    ).first()
                    
                    # Get all batches this teacher teaches to parent's children
                    batches = batch.objects.filter(
                        teacher=teacher_obj,
                        entrolment__child__parent_id=parent_obj,
                        entrolment__status='active'
                    ).distinct()
                    
                    # Get all children this teacher teaches to this parent
                    taught_children = child.objects.filter(
                        parent_id=parent_obj,
                        entrolment__batch_id__teacher=teacher_obj,
                        entrolment__status='active'
                    ).distinct()
                    
                    teacher_data.append({
                        'teacher': teacher_obj,
                        'batches': batches,
                        'review': review,
                        'children': taught_children
                    })
        
        context = {
            'teachers': teacher_data,
            'parent': parent_obj
        }
        return render(request, 'reviewandfeedback.html', context)
        
    except parent.DoesNotExist:
        messages.error(request, "Parent not found")
        return redirect('parenthome')

def submit_review(request, teacher_id):
    if 'user_id' not in request.session:
        return redirect('login')
    
    if request.method == 'POST':
        try:
            parent_obj = parent.objects.get(id=request.session['user_id'])
            teacher_obj = teacher.objects.get(id=teacher_id)
            child_obj = child.objects.get(
                id=request.POST.get('child_id'), 
                parent_id=parent_obj
            )
            
            # Verify the child is actually taught by this teacher
            if not entrolment.objects.filter(
                child=child_obj,
                batch_id__teacher=teacher_obj,
                status='active'
            ).exists():
                messages.error(request, "This teacher doesn't teach the selected child")
                return redirect('teacher_list')
            
            rating = int(request.POST.get('rating'))
            review_text = request.POST.get('review', '').strip()
            
            # Update or create review
            TeacherReview.objects.update_or_create(
                teacher=teacher_obj,
                parent=parent_obj,
                child=child_obj,
                defaults={
                    'rating': rating,
                    'review': review_text if review_text else None
                }
            )
            
            messages.success(request, "Thank you for your review!")
            return redirect('teacher_list')
            
        except (parent.DoesNotExist, teacher.DoesNotExist, child.DoesNotExist):
            messages.error(request, "Invalid data submitted")
            return redirect('teacher_list')
        except ValueError:
            messages.error(request, "Invalid rating value")
            return redirect('teacher_list')
    
    return redirect('teacher_list')
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib.colors import black, HexColor
from django.http import HttpResponse
from .models import child
from teacherapp.models import batch as batch_model  # avoid conflict with built-in 'batch'

def download_certificate(request, child_id, batch_id):
    try:
        student = child.objects.get(id=child_id)
        selected_batch = batch_model.objects.get(id=batch_id)
    except (child.DoesNotExist, batch_model.DoesNotExist):
        return HttpResponse("Invalid student or batch", status=404)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{student.name}_certificate.pdf"'

    p = canvas.Canvas(response, pagesize=A4)
    width, height = A4

    # === Border ===
    p.setStrokeColor(HexColor("#2c3e50"))
    p.setLineWidth(4)
    p.rect(30, 30, width - 60, height - 60)

    # === Header / Logo ===
    p.setFont("Helvetica-Bold", 28)
    p.setFillColor(HexColor("#1abc9c"))
    p.drawCentredString(width / 2, height - 80, "🏆 VacacyVibes")

    # === Certificate Title ===
    p.setFillColor(black)
    p.setFont("Helvetica-Bold", 32)
    p.drawCentredString(width / 2, height - 140, "Certificate of Completion")

    # === Subtitle ===
    p.setFont("Helvetica", 16)
    p.drawCentredString(width / 2, height - 180, "This is to certify that")

    # === Student Name ===
    p.setFont("Helvetica-Bold", 22)
    p.setFillColor(HexColor("#34495e"))
    p.drawCentredString(width / 2, height - 220, student.name)

    # === Completion text ===
    p.setFont("Helvetica", 16)
    p.setFillColor(black)
    p.drawCentredString(width / 2, height - 260, "has successfully completed the batch")

    # === Batch Name ===
    p.setFont("Helvetica-Bold", 18)
    p.drawCentredString(width / 2, height - 290, selected_batch.batchname)

    # === Presented by ===
    p.setFont("Helvetica", 14)
    p.drawCentredString(width / 2, height - 330, "Presented by VacacyVibes Academy")

    # === Footer URL ===
    p.setFont("Helvetica-Oblique", 10)
    p.drawRightString(width - 40, 40, "www.vacacyvibes.com")

    p.showPage()
    p.save()
    return response

