from django.shortcuts import render,redirect, get_object_or_404
from .models import *
from django.contrib import messages
from homeapp.models import*
from django import template
from parentapp .models import*
register = template.Library()

@register.filter(name='get_item')
def get_item(dictionary, key):
    """ Returns the value from a dictionary using a key. """
    return dictionary.get(key)


def teacherhome(request):
    return render(request,'teacherhome.html')

def add_batch(request):
    if 'user_id' not in request.session:
        messages.error(request, "User not logged in.")
        return redirect('login')  # Redirect to login if session is missing

    teacher_id = request.session['user_id']
    teachers = teacher.objects.get(id=teacher_id)

    if request.method == 'POST':
        batch_name = request.POST.get('batchname')
        batchs = batch.objects.create(batchname=batch_name, teacher_id=teacher_id)
        messages.success(request, f"Batchs '{batch_name}' added successfully!")
        return redirect('add_batch')

    batches = batch.objects.filter(teacher_id=teacher_id)  # Show only the teacher's batches
    return render(request, 'addbatch.html', {'batches': batches})
    
def delete_batch(request, batch_id):
    batch_obj = get_object_or_404(batch, id=batch_id)

    if request.method == 'POST':
        # Delete all schedules linked to this batch first
        batchschedule.objects.filter(batch=batch_obj).delete()
        # Now delete the batch itself
        batch_obj.delete()
        messages.success(request, "Batch deleted successfully!")
        return redirect('add_batch')  # Redirect to batch list page

    return render(request, 'confirm_delete.html', {'batch': batch_obj})


def set_schedule(request, batch_id):
    batch_obj = get_object_or_404(batch, id=batch_id)
    days_list = days.objects.all()
    existing_schedules = batchschedule.objects.filter(batch=batch_obj)

    # Convert schedules to a dictionary for quick lookup
    schedule_dict = {schedule.day.id: schedule for schedule in existing_schedules}

    # Create a list of schedule data
    schedule_data = []
    for day in days_list:
        schedule = schedule_dict.get(day.id)
        schedule_data.append({
            'day': day,
            'id': schedule.id if schedule else None,  # Include schedule ID if it exists
            'timefrom': schedule.timefrom if schedule else '',
            'timeto': schedule.timeto if schedule else '',
        })

    if request.method == 'POST':
        selected_day_id = request.POST.get('day_id')
        time_from = request.POST.get('timefrom')
        time_to = request.POST.get('timeto')

        if selected_day_id and time_from and time_to:
            day_obj = get_object_or_404(days, id=selected_day_id)
            schedule, created = batchschedule.objects.update_or_create(
                batch=batch_obj,
                day=day_obj,
                defaults={'timefrom': time_from, 'timeto': time_to}
            )

        messages.success(request, f"Schedule updated for batch '{batch_obj.batchname}'!")
        return redirect('set_schedule', batch_id=batch_id)

    return render(request, 'setschedule.html', {'batch': batch_obj, 'schedule_data': schedule_data})



def delete_schedule(request, schedule_id):
    print(f"Deleting schedule with ID: {schedule_id}")  # Debugging line
    schedule = get_object_or_404(batchschedule, id=schedule_id)
    batch_id = schedule.batch.id  # Get batch ID before deleting
    schedule.delete()
    messages.success(request, "Schedule deleted successfully!")
    return redirect('set_schedule', batch_id=batch_id) 


from .forms import TeacherProfileForm, TeacherFeeForm, TeacherLocationForm
def update_teacher_profile(request):
    teacher_id = request.session['user_id']
    teacher_instance = teacher.objects.get(id=teacher_id)

    fee_instance, _ = TeacherFee.objects.get_or_create(teacher=teacher_instance)
    location_instance, _ = TeacherLocation.objects.get_or_create(teacher=teacher_instance)

    if request.method == "POST":
        profile_form = TeacherProfileForm(request.POST, request.FILES, instance=teacher_instance)
        fee_form = TeacherFeeForm(request.POST, instance=fee_instance)

        # Update Latitude and Longitude
        latitude = request.POST.get('latitude')
        longitude = request.POST.get('longitude')

        location_instance.latitude = latitude
        location_instance.longitude = longitude

        if profile_form.is_valid() and fee_form.is_valid():
            profile_form.save()
            fee_form.save()
            location_instance.save()  # Save updated location
            return redirect('update_teacher_profile')

    else:
        profile_form = TeacherProfileForm(instance=teacher_instance)
        fee_form = TeacherFeeForm(instance=fee_instance)

    return render(request, 'teacherprofile.html', {
        'profile_form': profile_form,
        'fee_form': fee_form,
        'location_form': location_instance
    })








from django.http import JsonResponse


def teacher_batches(request):
    teacher_id = request.session.get('user_id')  # Get logged-in teacher ID
    batches = batch.objects.filter(teacher_id=teacher_id)  # Fetch teacher's batches

    # Get selected batch ID from request
    batch_id = request.GET.get('batch_id', None)
    selected_batch = batch.objects.filter(id=batch_id).first() if batch_id else batches.first()

    # Fetch students enrolled in the selected batch
    students = entrolment.objects.filter(batch_id=selected_batch).select_related('child') if selected_batch else []

    # If AJAX request, return student data as JSON
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        student_data = [
            {
                "photo": enrolment.child.photo.url if enrolment.child.photo else "",
                "name": enrolment.child.name,
                "gender": enrolment.child.gender,
                "dob": enrolment.child.dob.strftime("%Y-%m-%d"),
                "hobbies": enrolment.child.hobbies or "N/A",
                "joiningdate": enrolment.joiningdate.strftime("%Y-%m-%d"),
                "status": enrolment.status,
            }
            for enrolment in students
        ]
        return JsonResponse({"students": student_data})

    return render(request, 'studentdetails.html', {'batches': batches, 'students': students, 'selected_batch': selected_batch})



def issue_certificate(request):
    enrolment_id = request.POST.get('enrolment_id')

    try:
        enrolment = entrolment.objects.get(id=enrolment_id)
        enrolment.certificate_issued = True
        enrolment.save()
        return JsonResponse({'success': True})
    except entrolment.DoesNotExist:
        return JsonResponse({'success': False, 'error': 'Enrolment not found'})

from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse

import json

def student_progress(request):
    child_id = request.GET.get('child_id')
    batch_id = request.GET.get('batch_id')
    batch_id = int(batch_id) 
    Child = get_object_or_404(child, id=child_id)
    Batch = get_object_or_404(batch, id=batch_id)
    progress_records = progress.objects.filter(child=child_id, batch=batch_id).order_by('-date')

    return render(request, "student_progress.html", {
        "child": Child,
        "batch": Batch,
        "progress_records": progress_records
    })

def add_progress(request):
    if request.method == "POST":
        data = json.loads(request.body)
        Child = get_object_or_404(child, id=data["child_id"])
        Batch = get_object_or_404(batch, id=data["batch_id"])

        progress.objects.create(
            child=Child,
            batch=Batch,
            details=data["details"],
            score=data["score"]
        )

        return JsonResponse({"success": True})
    return JsonResponse({"success": False}, status=400)



from django.shortcuts import render, get_object_or_404
from datetime import date


def teacher_payment(request, child_id, batch_id):
    teacher_id = request.session.get('user_id')

    # Get enrollment details
    enrolment = get_object_or_404(entrolment, child_id=child_id, batch_id=batch_id)

    # Get teacher's fee
    teacher_fee = get_object_or_404(TeacherFee, teacher_id=teacher_id)

    # Calculate expected fee based on months since enrollment
    today = date.today()
    months_enrolled = (today.year - enrolment.joiningdate.year) * 12 + today.month - enrolment.joiningdate.month+1
    expected_fee = months_enrolled * teacher_fee.fee  # Assuming fee is monthly

    # Retrieve payments (Fixing the Query)
    payments = payment.objects.filter(entrolment=enrolment)  # Correct way to filter payments

    # Calculate total paid
    total_paid = sum(payment.amount for payment in payments)
    final_paid = total_paid + 100
    # Calculate due amount
    due_amount = max(expected_fee - final_paid, 0)

    context = {
        'enrolment': enrolment,
        'teacher_fee': teacher_fee.fee,
        'expected_fee': expected_fee,
        'final_paid': final_paid,
        'due_amount': due_amount,
        'payments': payments
    }

    return render(request, 'teacherpayment.html', context)


from django.utils.timezone import now
def classlink(request):
    teacher_id = request.session.get('user_id')  
    batches = batch.objects.filter(teacher_id=teacher_id)  

    today = now().date()  # Get today's date

    for b in batches:
        # Fetch batch schedules
        b.schedules = batchschedule.objects.filter(batch=b).select_related('day')

        # Fetch all class links from today onwards (Updated foreign key reference)
        b.class_links = shedule.objects.filter(batch=b, date__gte=today).order_by('date')

    return render(request, 'classlinks.html', {'batches': batches})

def delete_class_link(request, link_id):
    if request.method == "POST":
        class_link = get_object_or_404(shedule, id=link_id)
        class_link.delete()
        return JsonResponse({"message": "Class link deleted successfully!"})
    return JsonResponse({"error": "Invalid request"}, status=400)
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt


@csrf_exempt
def save_meeting_link(request):
    if request.method == "POST":
        data = json.loads(request.body)
        batch_id = data.get("batch_id")  # Use batch ID instead of batchschedule ID
        meeting_link = data.get("meeting_link")
        meeting_date = data.get("date")

        try:
            batch_instance = batch.objects.get(id=batch_id)
        except batch.DoesNotExist:
            return JsonResponse({"error": "Batch not found"}, status=400)

        # Check if a meeting link already exists for this batch on the same date
        existing_schedule = shedule.objects.filter(batch=batch_instance, date=meeting_date).first()

        if existing_schedule:
            return JsonResponse({"message": "Link exists", "id": existing_schedule.id})

        # Save new meeting link
        new_schedule = shedule.objects.create(
            batch=batch_instance,  # ✅ Use batch instance
            links=meeting_link,
            date=meeting_date
        )

        return JsonResponse({"message": "Meeting link saved successfully", "schedule_id": new_schedule.id})

    return JsonResponse({"error": "Invalid request"}, status=400)
def update_meeting_link(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            schedule_id = data.get("schedule_id")
            new_link = data.get("meeting_link")

            if not schedule_id or not new_link:
                return JsonResponse({"message": "Missing schedule_id or meeting_link"}, status=400)

            # ✅ Debugging: Check if schedule exists
            existing_entry = get_object_or_404(shedule, id=schedule_id)

            print(f"🔍 Before Update: ID={existing_entry.id}, Link={existing_entry.links}")  # 🔍 Debug

            # ✅ Update and save
            existing_entry.links = new_link
            existing_entry.save()

            # 🔍 Debugging: Check if update is successful
            updated_entry = shedule.objects.get(id=schedule_id)
            print(f"✅ After Update: ID={updated_entry.id}, Link={updated_entry.links}")  # 🔍 Debug

            return JsonResponse({"message": "Meeting link updated successfully!"}, status=200)

        except json.JSONDecodeError:
            return JsonResponse({"message": "Invalid JSON format. Please check the request body."}, status=400)

        except shedule.DoesNotExist:
            return JsonResponse({"message": "Schedule not found!"}, status=404)

        except Exception as e:
            return JsonResponse({"message": f"An unexpected error occurred: {str(e)}"}, status=500)

    return JsonResponse({"message": "Invalid request method"}, status=405)
def batch_schedule(request, batch_id):
    batch_obj = get_object_or_404(batch, id=batch_id)  # Get batch details
    schedule = batchschedule.objects.filter(batch=batch_obj)  # Fetch batch schedule
    return render(request, 'batch_schedule.html', {'batch': batch_obj, 'schedule': schedule})

def startclass(request):
    teacher_id = request.session.get('user_id')
    if not teacher_id:
        return render(request, 'error.html', {'message': 'Teacher not logged in'})
    
    batches = batch.objects.filter(teacher_id=teacher_id)
    return render(request, 'startclass.html', {'batches': batches})

def get_class_links(request):
    batch_id = request.GET.get('batch_id')
    if not batch_id:
        return JsonResponse({'error': 'Batch ID required'}, status=400)
    
    try:
        today = date.today()
        day_name = today.strftime('%A')  # e.g. "Monday"
        
        # Get today's schedule
        schedule = batchschedule.objects.filter(
            batch_id=batch_id,
            day__dayname=day_name
        ).first()
        
        # Get today's links
        links = shedule.objects.filter(
            batch_id=batch_id,
            date=today
        )
        
        # Get enrolled students
        enrollments = entrolment.objects.filter(
            batch_id=batch_id,
            status='active'
        ).select_related('child')
        
        students = []
        for enrollment in enrollments:
            student = {
                'id': enrollment.child.id,
                'name': enrollment.child.name,
                'photo': enrollment.child.photo.url if enrollment.child.photo else None,
                'gender': enrollment.child.gender,
                'hobbies': enrollment.child.hobbies
            }
            students.append(student)
        
        response_data = {
            'status': 'success',
            'batch_id': batch_id,
            'date': today.strftime('%Y-%m-%d'),
            'day_name': day_name,
            'schedule': {
                'time_from': schedule.timefrom.strftime('%H:%M') if schedule else None,
                'time_to': schedule.timeto.strftime('%H:%M') if schedule else None
            } if schedule else None,
            'links': [
                {
                    'url': link.links,
                    'title': f"Class Link - {today.strftime('%b %d')}"
                } for link in links
            ],
            'students': students
        }
        
        return JsonResponse(response_data)
    
    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'error': str(e)
        }, status=500)



# aipart 30/3/25
import cv2
import face_recognition
import os
import numpy as np
from django.http import StreamingHttpResponse, JsonResponse
from django.views.decorators import gzip
import time
from datetime import datetime
from django.shortcuts import render
import pandas as pd
from django.conf import settings
from django.core.files.storage import FileSystemStorage
from PIL import Image
import logging
import imghdr

# Set up logging
logger = logging.getLogger(__name__)

# Global variables for attendance
attendance_data = {
    'is_running': False,
    'known_face_encodings': [],
    'known_face_names': [],
    'present_students': set(),
    'batch_id': None,
    'camera': None
}

def validate_and_convert_image(image_path):
    """Validate image and convert to proper RGB format"""
    try:
        # Check if file exists
        if not os.path.isfile(image_path):
            logger.error(f"Image file not found: {image_path}")
            return None

        # Try with PIL first as it handles more image formats
        try:
            pil_image = Image.open(image_path)
            
            # Convert to RGB if not already (handles PNG, JPEG, etc.)
            if pil_image.mode != 'RGB':
                if pil_image.mode == 'RGBA':
                    # Create a white background for transparent images
                    background = Image.new('RGB', pil_image.size, (255, 255, 255))
                    background.paste(pil_image, mask=pil_image.split()[3])  # 3 is the alpha channel
                    pil_image = background
                else:
                    pil_image = pil_image.convert('RGB')
            
            # Convert to numpy array
            image_array = np.array(pil_image)
            
            # Ensure proper data type (8-bit unsigned)
            if image_array.dtype != np.uint8:
                image_array = image_array.astype(np.uint8)
                
            return image_array
            
        except Exception as pil_error:
            logger.warning(f"PIL processing failed: {str(pil_error)}")
            
            # Fallback to OpenCV if PIL fails
            try:
                img = cv2.imread(image_path)
                if img is None:
                    logger.error("OpenCV failed to read image")
                    return None
                
                # Convert from BGR to RGB
                rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
                return rgb_img
                
            except Exception as cv_error:
                logger.error(f"OpenCV processing failed: {str(cv_error)}")
                return None
                
    except Exception as e:
        logger.error(f"Image validation failed: {str(e)}")
        return None

def load_student_faces(batch_id):
    """Load student faces with comprehensive image validation"""
    global attendance_data
    
    # Clear previous data
    attendance_data['known_face_encodings'] = []
    attendance_data['known_face_names'] = []
    attendance_data['present_students'] = set()
    attendance_data['batch_id'] = batch_id
    
    # Get all students in this batch
    enrollments = entrolment.objects.filter(batch_id=batch_id).select_related('child')
    
    for enrollment in enrollments:
        child_obj = enrollment.child
        if child_obj.photo:
            try:
                image_path = os.path.join(settings.MEDIA_ROOT, child_obj.photo.name)
                logger.info(f"Processing image for {child_obj.name} at {image_path}")
                
                # Validate and convert image
                image = validate_and_convert_image(image_path)
                if image is None:
                    logger.warning(f"Invalid image for {child_obj.name}")
                    continue
                
                # Verify image properties before face recognition
                if len(image.shape) != 3 or image.shape[2] != 3:
                    logger.warning(f"Invalid image dimensions for {child_obj.name}")
                    continue
                
                # Get face encodings
                try:
                    # First detect face locations
                    face_locations = face_recognition.face_locations(image)
                    if not face_locations:
                        logger.warning(f"No faces detected for {child_obj.name}")
                        continue
                    
                    # Get encodings for the first face found
                    encodings = face_recognition.face_encodings(image, known_face_locations=[face_locations[0]])
                    if encodings:
                        attendance_data['known_face_encodings'].append(encodings[0])
                        attendance_data['known_face_names'].append(child_obj.name)
                        logger.info(f"Successfully processed face for {child_obj.name}")
                    else:
                        logger.warning(f"No encodings generated for {child_obj.name}")
                except Exception as face_error:
                    logger.error(f"Face encoding error for {child_obj.name}: {str(face_error)}")
                    
            except Exception as e:
                logger.error(f"Error processing {child_obj.name}: {str(e)}")

def initialize_camera():
    """Initialize camera with robust error handling"""
    try:
        if attendance_data['camera'] is None or not attendance_data['camera'].isOpened():
            attendance_data['camera'] = cv2.VideoCapture(0)
            if not attendance_data['camera'].isOpened():
                raise RuntimeError("Camera failed to open")
            
            # Set camera properties
            attendance_data['camera'].set(cv2.CAP_PROP_FRAME_WIDTH, 640)
            attendance_data['camera'].set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
            attendance_data['camera'].set(cv2.CAP_PROP_FPS, 30)
            
            # Warm-up period
            for _ in range(5):
                attendance_data['camera'].read()
            
            logger.info("Camera initialized successfully")
            return True
    except Exception as e:
        logger.error(f"Camera initialization failed: {str(e)}")
        return False
    return True

def release_camera():
    """Release camera resources safely"""
    try:
        if attendance_data['camera'] is not None:
            if attendance_data['camera'].isOpened():
                attendance_data['camera'].release()
            attendance_data['camera'] = None
            logger.info("Camera released successfully")
    except Exception as e:
        logger.error(f"Error releasing camera: {str(e)}")

@gzip.gzip_page
def video_feed(request):
    """Video streaming with comprehensive frame processing"""
    try:
        return StreamingHttpResponse(gen_frames(), content_type="multipart/x-mixed-replace;boundary=frame")
    except Exception as e:
        logger.error(f"Video feed error: {str(e)}")
        return JsonResponse({'status': 'error', 'message': 'Video feed unavailable'})

def gen_frames():
    """Generate video frames with robust face detection"""
    if not initialize_camera():
        logger.error("Camera initialization failed")
        return
    
    process_this_frame = True
    
    try:
        while attendance_data['is_running']:
            success, frame = attendance_data['camera'].read()
            if not success:
                logger.warning("Frame read failed")
                break
            
            # Convert and resize frame
            try:
                # Resize for faster processing
                small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
                
                # Convert BGR to RGB
                rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)
                
                # Ensure proper data type
                if rgb_small_frame.dtype != np.uint8:
                    rgb_small_frame = rgb_small_frame.astype(np.uint8)
            except Exception as conv_error:
                logger.error(f"Frame conversion error: {str(conv_error)}")
                continue
            
            # Face detection
            if process_this_frame and attendance_data['known_face_encodings']:
                try:
                    face_locations = face_recognition.face_locations(rgb_small_frame)
                    face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)
                    
                    face_names = []
                    for face_encoding in face_encodings:
                        matches = face_recognition.compare_faces(
                            attendance_data['known_face_encodings'], 
                            face_encoding,
                            tolerance=0.5
                        )
                        name = "Unknown"
                        
                        if True in matches:
                            first_match_index = matches.index(True)
                            name = attendance_data['known_face_names'][first_match_index]
                            attendance_data['present_students'].add(name)
                        
                        face_names.append(name)
                except Exception as face_error:
                    logger.error(f"Face detection error: {str(face_error)}")
                    face_locations = []
                    face_names = []
            
            process_this_frame = not process_this_frame
            
            # Draw results
            for (top, right, bottom, left), name in zip(face_locations, face_names):
                top *= 4; right *= 4; bottom *= 4; left *= 4
                cv2.rectangle(frame, (left, top), (right, bottom), (0, 0, 255), 2)
                cv2.rectangle(frame, (left, bottom - 35), (right, bottom), (0, 0, 255), cv2.FILLED)
                cv2.putText(frame, name, (left + 6, bottom - 6), 
                            cv2.FONT_HERSHEY_DUPLEX, 1.0, (255, 255, 255), 1)
            
            # Encode frame
            try:
                ret, buffer = cv2.imencode('.jpg', frame)
                if ret:
                    yield (b'--frame\r\n'
                           b'Content-Type: image/jpeg\r\n\r\n' + buffer.tobytes() + b'\r\n')
            except Exception as enc_error:
                logger.error(f"Frame encoding error: {str(enc_error)}")
                continue
    finally:
        release_camera()

def start_attendance(request):
    """Start attendance with comprehensive validation"""
    if request.method == 'POST':
        batch_id = request.POST.get('batch_id')
        if batch_id:
            try:
                load_student_faces(int(batch_id))
                if not attendance_data['known_face_encodings']:
                    logger.warning("No valid face encodings found")
                    return JsonResponse({
                        'status': 'error',
                        'message': 'No recognizable faces found in student photos'
                    })
                
                attendance_data['is_running'] = True
                logger.info(f"Attendance started for batch {batch_id}")
                return JsonResponse({'status': 'success'})
            except Exception as e:
                logger.error(f"Attendance start failed: {str(e)}")
                return JsonResponse({
                    'status': 'error',
                    'message': 'Failed to initialize attendance system'
                })
    return JsonResponse({'status': 'error', 'message': 'Invalid request'})

def stop_attendance(request):
    """Stop attendance and generate report with validation"""
    if request.method == 'POST':
        attendance_data['is_running'] = False
        batch_id = attendance_data['batch_id']
        
        if batch_id:
            try:
                enrollments = entrolment.objects.filter(batch_id=batch_id).select_related('child')
                
                attendance_records = []
                for enrollment in enrollments:
                    student_name = enrollment.child.name
                    status = 'Present' if student_name in attendance_data['present_students'] else 'Absent'
                    attendance_records.append({
                        'Student ID': enrollment.child.id,
                        'Name': student_name,
                        'Status': status,
                        'Date': datetime.now().strftime('%Y-%m-%d'),
                        'Time': datetime.now().strftime('%H:%M:%S'),
                        'Batch': enrollment.batch_id.batchname
                    })
                
                # Create report directory if not exists
                report_dir = os.path.join(settings.MEDIA_ROOT, 'attendance_reports')
                os.makedirs(report_dir, exist_ok=True)
                
                # Generate filename with timestamp
                filename = f'attendance_{batch_id}_{datetime.now().strftime("%Y%m%d_%H%M%S")}.xlsx'
                file_path = os.path.join(report_dir, filename)
                
                # Save to Excel
                pd.DataFrame(attendance_records).to_excel(file_path, index=False)
                
                # Return response
                fs = FileSystemStorage()
                return JsonResponse({
                    'status': 'success',
                    'report_url': fs.url(os.path.join('attendance_reports', filename)),
                    'present': len(attendance_data['present_students']),
                    'absent': len(attendance_data['known_face_names']) - len(attendance_data['present_students']),
                    'total': len(attendance_data['known_face_names'])
                })
            except Exception as e:
                logger.error(f"Report generation failed: {str(e)}")
                return JsonResponse({
                    'status': 'error',
                    'message': 'Failed to generate attendance report'
                })
    return JsonResponse({'status': 'error', 'message': 'Invalid request'})





from django.http import JsonResponse
import json

def stop_camera(request):
    """Stop the camera feed without generating report"""
    if request.method == 'POST':
        global attendance_data
        attendance_data['is_running'] = False
        if attendance_data['camera'] and attendance_data['camera'].isOpened():
            attendance_data['camera'].release()
            attendance_data['camera'] = None
        return JsonResponse({'status': 'success', 'message': 'Camera stopped'})
    return JsonResponse({'status': 'error', 'message': 'Invalid request'})

def attendance_status(request):
    """Get current attendance status"""
    global attendance_data
    return JsonResponse({
        'is_running': attendance_data['is_running'],
        'present_count': len(attendance_data['present_students']),
        'total_count': len(attendance_data['known_face_names'])
    })

def attendance_report(request):
    """Display attendance report"""
    batch_id = request.GET.get('batch_id')
    report_url = request.GET.get('report_url')
    present = request.GET.get('present', 0)
    absent = request.GET.get('absent', 0)
    total = request.GET.get('total', 0)
    
    # Get batch name
    batch_name = batch.objects.get(id=batch_id).batchname if batch_id else "Unknown Batch"
    
    # Get attendance records from the Excel file
    report_path = os.path.join(settings.MEDIA_ROOT, report_url.replace(settings.MEDIA_URL, ''))
    try:
        df = pd.read_excel(report_path)
        attendance_records = df.to_dict('records')
    except Exception as e:
        attendance_records = []
    
    return render(request, 'attendance_report.html', {
        'batch_name': batch_name,
        'report_url': report_url,
        'present': present,
        'absent': absent,
        'total': total,
        'attendance_records': attendance_records
    })    