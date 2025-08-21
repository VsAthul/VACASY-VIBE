from django.shortcuts import render, redirect
from .forms import*
from .models import*
from django.contrib import messages
from homeapp.models import*
from parentapp.models import*
from datetime import datetime, date
from django.db.models import Q
# Create your views here.
def adminhomes(request):
    return render(request,'adminhome.html')


def viewpayments(request):
    # Get all payment records with related data using select_related for optimization
    payments = adminpayment.objects.select_related(
        'entrolment',
        'entrolment__child',
        'entrolment__child__parent_id',
        'entrolment__category',
        'entrolment__batch_id__teacher'
    ).all().order_by('-date')  # Order by date descending
    
    courses = set(p.entrolment.category for p in payments if p.entrolment.category)
    
    # Handle course filter
    selected_course = request.GET.get('course')
    if selected_course and selected_course != 'all':
        payments = payments.filter(entrolment__category__id=selected_course)
    
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    
    if start_date and end_date:
        try:
            start_date = datetime.strptime(start_date, '%Y-%m-%d').date()
            end_date = datetime.strptime(end_date, '%Y-%m-%d').date()
            payments = payments.filter(date__range=[start_date, end_date])
        except ValueError:
            pass
    
    # Default sorting by date (newest first)
    payments = payments.order_by('-date')

    context = {
        'adminpayment': payments,
        'courses': courses,
        'selected_course': selected_course,
        'start_date': start_date,
        'end_date': end_date,    }
    
    return render(request, 'viewpayment.html', context)

def categories(request):
    if request.method=="GET":
        form=categoryForm()
        categories=category.objects.all()
        return render(request,'category.html',{'form':form,'categories':categories})
    else:
        form=categoryForm(request.POST, request.FILES)
        print(form.errors)
        if form.is_valid():
            form.save()
            categories=category.objects.all()
            messages.success(request, 'Category added successfully!')
            form=categoryForm()
            return render(request,'category.html',{'form':form,'categories':categories})
        else:
            messages.error(request, 'There was an error adding the category. Please try again.')
            print("Form is not valid")
            print(form.errors)
            return render(request,'category.html',{'form':form})
        
def deletecategory(request,id):
      category.objects.filter(id=id).delete()
      form=categoryForm()
      categories=category.objects.all()
      return render(request,'category.html',{'form':form,'categories':categories})


def activity(request):
    if request.method=="GET":
        form=activitiesForm(request.POST)
        activity_list=activities.objects.all()
        return render(request,'activities.html',{'form':form,'activity':activity_list})
    else:
        form=activitiesForm(request.POST)
        print(form.errors)
        if form.is_valid():
            form.save()
            activity_list=activities.objects.all()
            messages.success(request, 'Activity added successfully!')
            form=activitiesForm()
            return render(request,'activities.html',{'form':form,'activity':activity_list})
        else:
            messages.error(request, 'There was an error adding the activity. Please try again.')
            print("Form is not valid")
            print(form.errors)
            return render(request,'activities.html',{'form':form})

        
def deleteactivity(request,id):
      activities.objects.filter(id=id).delete()
      form=activitiesForm()
      activity_list=activities.objects.all()
      return render(request,'activities.html',{'form':form,'activity':activity_list})
def manageteacher(request):
    if request.method=="GET":
        search_query = request.GET.get('search', '').strip()
        teachers=teacher.objects.filter(status='pending')

        if search_query:
            teachers = teachers.filter(
                Q(name__icontains=search_query) |
                Q(phone_number__icontains=search_query))
        
        return render(request, 'teacher.html', {
            'teachers': teachers,
            'search_query': search_query  # Pass search query back to template
        })
def approveteacher(request,id):
        teacher.objects.filter(id=id).update(status="approve")
        teachers=teacher.objects.filter(status='pending')
        return render(request,'teacher.html',{'teachers':teachers})
def approvedteacher(request):
    if request.method=="GET":
        teachers=teacher.objects.filter(status='approve').select_related('category')
        all_categories = category.objects.all()  # Get all categories for the filter dropdown
    
    # Handle search filters
    name_query = request.GET.get('name','')
    category_query = request.GET.get('category','')
    
    if name_query:
        teachers = teachers.filter(name__icontains=name_query)
    
    if category_query and category_query != 'all':
        teachers = teachers.filter(category_id=category_query)
    
    context = {
        'teachers': teachers,
        'categories': all_categories,
        'category_query' : category_query,
        'name_query' : name_query,
        }
    return render(request,'approvedteacher.html',context)
def rejectteacher(request,id):
        teacherdata=teacher.objects.get(id=id)
        login_id=teacherdata.login_id_id
        teacher.objects.get(id=id).delete()
        login.objects.filter(id=login_id).delete()
        teachers=teacher.objects.filter(status='approve')
        return render(request,'teacher.html',{'teachers':teachers})
