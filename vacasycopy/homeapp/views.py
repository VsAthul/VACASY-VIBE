from django.shortcuts import render,redirect
from homeapp.form import *
from parentapp.models import*
from adminapp.models import*
from django.db.models import Avg, Count
from django.db.models import Prefetch
# Create your views here.
from django.db.models import Avg, Count


def index(request):
    # Get all teachers with their average rating and review count
    teachers = teacher.objects.annotate(
        average_rating=Avg('teacherreview__rating'),
        review_count=Count('teacherreview')
    ).prefetch_related(
        Prefetch('teacherreview_set', 
                queryset=TeacherReview.objects.select_related('parent', 'child'),
                to_attr='reviews')
    ).select_related('category')
    
    # Get all categories to display fees
   
    
    # Prepare teacher data
    teacher_list = []
    for t in teachers:
        teacher_data = {
            'teacher': t,
           
            'average_rating': t.average_rating or 0,
            'review_count': t.review_count,
            'reviews': t.reviews,
            'recent_review': t.reviews[0] if t.reviews else None
        }
        teacher_list.append(teacher_data)
    print(teacher_list)
    context = {
        'teacher_list': teacher_list,
        # ... your other context data ...
    }
    return render(request, 'index.html', context)
def about(request):
    return render(request,'about.html')

def contact(request):
    return render(request,'contactus.html')

def teacherreg(request):
    if request.method == "GET":
        form = TeacherRegForm()
        return render(request, 'teacherreg.html', {'form': form})
    else:
        form = TeacherRegForm(request.POST, request.FILES)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            login_data = login(email=email, password=password, usertype="teacher")
            login_data.save()
            last_inserted_id = login_data.id
            obj = form.save(commit=False)
            obj.login_id_id = last_inserted_id
            obj.save()
            last_inserted_id = obj.id
 
            message = "Registration successful!"
            print(f"Registration successful for email: {email}")
            return render(request, "index.html", {'message': message})
        else:
            print("Form errors:", form.errors)
            return render(request, 'teacherreg.html', {'form': form})
        


    
def parentreg(request):
    if request.method == "GET":
        form = ParentRegForm()
        return render(request, 'parentreg.html', {'form': form})
    else:
        form = ParentRegForm(request.POST, request.FILES)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            login_data = login(email=email, password=password, usertype="parent")
            login_data.save()
            last_inserted_id = login_data.id
            obj = form.save(commit=False)
            obj.login_id_id = last_inserted_id
            obj.save()
            last_inserted_id = obj.id
 
            message = "Registration successful!"
            print(f"Registration successful for email: {email}")
            return render(request, "index.html", {'message': message})
        else:
            print("Form errors:", form.errors)
            return render(request, 'parentreg.html', {'form': form})

def logins(request):
    if request.method=="POST":
        formuser=loginForms()    
        email = request.POST.get('email')
        print(email)
        password = request.POST.get('password')
        print(password)
        if login.objects.filter(email=email,password=password).exists():
            print("insiden login exist")
            userdetail=login.objects.get(email=email,password=password)
            login_id=userdetail.id
            print(login_id)

            if(userdetail.usertype=='admin'):
                return render(request, 'adminhome.html')
            if(userdetail.usertype=='student'):
                childobj=childlogin.objects.get(login_id_id=login_id)
                child_id = childobj.child_id # Get logged-in child's ID
                enrolled_batches = entrolment.objects.filter(child_id=child_id)  # Fetch batches
                activite=activities.objects.all()
                return render(request, 'childhome.html', {'batches': enrolled_batches,'activity':activite})
            if(userdetail.usertype=='teacher'):
                teacherdata=teacher.objects.get(login_id_id=login_id)
                request.session['user_id']=teacherdata.id
                print(teacherdata.id)
                return render(request, 'teacherhome.html')
            elif(userdetail.usertype=='parent'):
                parentdata=parent.objects.get(login_id_id=login_id)
                request.session['user_id']=parentdata.id
                print(parentdata.id)
                activity=activities.objects.all()
                return render(request, 'parenthome.html',{'activity':activity})
            
            else:
                return render(request, 'login.html',{'form':formuser}) 
        else:
                return render(request, 'login.html',{'form':formuser}) 
    else:
        form=loginForms()
        return render(request, 'login.html',{'form':form})
    
def logout_view(request):
    # Clear all session data
    request.session.flush()
    
    # Logout user (if using Django's auth system)
   

    # Redirect to login page or home page
    return redirect('index') 