from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.contrib import messages
from django.views.decorators.http import require_POST

from core.models import Service, Project, Testimonial, Inquiry
from core.forms import ServiceForm, ProjectForm, TestimonialForm, InquiryForm

# ==========================================
# PUBLIC FRONTEND VIEWS
# ==========================================

def home(request):
    services = Service.objects.all()
    projects = Project.objects.all()
    testimonials = Testimonial.objects.all()
    form = InquiryForm()
    
    context = {
        'services': services,
        'projects': projects,
        'testimonials': testimonials,
        'form': form,
        'categories': Project.CATEGORY_CHOICES
    }
    return render(request, 'home.html', context)

@require_POST
def submit_inquiry(request):
    form = InquiryForm(request.POST)
    if form.is_valid():
        form.save()
        return JsonResponse({
            'success': True,
            'message': 'Thank you! Your message has been sent successfully.'
        })
    else:
        errors = {field: error_list[0] for field, error_list in form.errors.items()}
        return JsonResponse({
            'success': False,
            'errors': errors
        }, status=400)


# ==========================================
# CUSTOM ADMIN PORTAL VIEWS
# ==========================================

def admin_login(request):
    if request.user.is_authenticated:
        return redirect('dashboard_home')
        
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            if user.is_staff:
                login(request, user)
                messages.success(request, f"Welcome back, {user.username}!")
                return redirect('dashboard_home')
            else:
                messages.error(request, "Access denied. Admin privileges required.")
        else:
            messages.error(request, "Invalid username or password.")
            
    return render(request, 'admin_login.html')

def admin_logout(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('home')

@login_required(login_url='admin_login')
def dashboard_home(request):
    # Retrieve stats for the dashboard counters
    service_count = Service.objects.count()
    project_count = Project.objects.count()
    testimonial_count = Testimonial.objects.count()
    inquiry_count = Inquiry.objects.count()
    unread_inquiry_count = Inquiry.objects.filter(is_read=False).count()
    
    # Recent items
    recent_inquiries = Inquiry.objects.all()[:5]
    
    context = {
        'service_count': service_count,
        'project_count': project_count,
        'testimonial_count': testimonial_count,
        'inquiry_count': inquiry_count,
        'unread_inquiry_count': unread_inquiry_count,
        'recent_inquiries': recent_inquiries,
        'active_tab': 'dashboard'
    }
    return render(request, 'dashboard.html', context)


# ==========================================
# CRUD FOR SERVICES
# ==========================================

@login_required(login_url='admin_login')
def service_list(request):
    services = Service.objects.all()
    return render(request, 'crud/service_list.html', {'services': services, 'active_tab': 'services'})

@login_required(login_url='admin_login')
def service_add(request):
    if request.method == 'POST':
        form = ServiceForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Service added successfully!")
            return redirect('service_list')
    else:
        form = ServiceForm()
    return render(request, 'crud/service_form.html', {'form': form, 'title': 'Add New Service', 'active_tab': 'services'})

@login_required(login_url='admin_login')
def service_edit(request, id):
    service = get_object_or_404(Service, id=id)
    if request.method == 'POST':
        form = ServiceForm(request.POST, instance=service)
        if form.is_valid():
            form.save()
            messages.success(request, "Service updated successfully!")
            return redirect('service_list')
    else:
        form = ServiceForm(instance=service)
    return render(request, 'crud/service_form.html', {'form': form, 'title': 'Edit Service', 'active_tab': 'services'})

@login_required(login_url='admin_login')
def service_delete(request, id):
    service = get_object_or_404(Service, id=id)
    if request.method == 'POST':
        service.delete()
        messages.success(request, "Service deleted successfully!")
        return redirect('service_list')
    return render(request, 'crud/confirm_delete.html', {'item': service, 'title': 'Delete Service', 'cancel_url': 'service_list', 'active_tab': 'services'})


# ==========================================
# CRUD FOR PROJECTS
# ==========================================

@login_required(login_url='admin_login')
def project_list(request):
    projects = Project.objects.all()
    return render(request, 'crud/project_list.html', {'projects': projects, 'active_tab': 'projects'})

@login_required(login_url='admin_login')
def project_add(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Project added successfully!")
            return redirect('project_list')
    else:
        form = ProjectForm()
    return render(request, 'crud/project_form.html', {'form': form, 'title': 'Add New Project', 'active_tab': 'projects'})

@login_required(login_url='admin_login')
def project_edit(request, id):
    project = get_object_or_404(Project, id=id)
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES, instance=project)
        if form.is_valid():
            form.save()
            messages.success(request, "Project updated successfully!")
            return redirect('project_list')
    else:
        form = ProjectForm(instance=project)
    return render(request, 'crud/project_form.html', {'form': form, 'title': 'Edit Project', 'active_tab': 'projects'})

@login_required(login_url='admin_login')
def project_delete(request, id):
    project = get_object_or_404(Project, id=id)
    if request.method == 'POST':
        project.delete()
        messages.success(request, "Project deleted successfully!")
        return redirect('project_list')
    return render(request, 'crud/confirm_delete.html', {'item': project, 'title': 'Delete Project', 'cancel_url': 'project_list', 'active_tab': 'projects'})


# ==========================================
# CRUD FOR TESTIMONIALS
# ==========================================

@login_required(login_url='admin_login')
def testimonial_list(request):
    testimonials = Testimonial.objects.all()
    return render(request, 'crud/testimonial_list.html', {'testimonials': testimonials, 'active_tab': 'testimonials'})

@login_required(login_url='admin_login')
def testimonial_add(request):
    if request.method == 'POST':
        form = TestimonialForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Testimonial added successfully!")
            return redirect('testimonial_list')
    else:
        form = TestimonialForm()
    return render(request, 'crud/testimonial_form.html', {'form': form, 'title': 'Add Testimonial', 'active_tab': 'testimonials'})

@login_required(login_url='admin_login')
def testimonial_edit(request, id):
    testimonial = get_object_or_404(Testimonial, id=id)
    if request.method == 'POST':
        form = TestimonialForm(request.POST, request.FILES, instance=testimonial)
        if form.is_valid():
            form.save()
            messages.success(request, "Testimonial updated successfully!")
            return redirect('testimonial_list')
    else:
        form = TestimonialForm(instance=testimonial)
    return render(request, 'crud/testimonial_form.html', {'form': form, 'title': 'Edit Testimonial', 'active_tab': 'testimonials'})

@login_required(login_url='admin_login')
def testimonial_delete(request, id):
    testimonial = get_object_or_404(Testimonial, id=id)
    if request.method == 'POST':
        testimonial.delete()
        messages.success(request, "Testimonial deleted successfully!")
        return redirect('testimonial_list')
    return render(request, 'crud/confirm_delete.html', {'item': testimonial, 'title': 'Delete Testimonial', 'cancel_url': 'testimonial_list', 'active_tab': 'testimonials'})


# ==========================================
# INQUIRIES MANAGEMENT
# ==========================================

@login_required(login_url='admin_login')
def inquiry_list(request):
    inquiries = Inquiry.objects.all()
    return render(request, 'crud/inquiry_list.html', {'inquiries': inquiries, 'active_tab': 'inquiries'})

@login_required(login_url='admin_login')
def inquiry_toggle_read(request, id):
    inquiry = get_object_or_404(Inquiry, id=id)
    inquiry.is_read = not inquiry.is_read
    inquiry.save()
    status = "read" if inquiry.is_read else "unread"
    messages.success(request, f"Inquiry marked as {status}.")
    return redirect('inquiry_list')

@login_required(login_url='admin_login')
def inquiry_delete(request, id):
    inquiry = get_object_or_404(Inquiry, id=id)
    if request.method == 'POST':
        inquiry.delete()
        messages.success(request, "Inquiry deleted successfully!")
        return redirect('inquiry_list')
    return render(request, 'crud/confirm_delete.html', {'item': inquiry, 'title': 'Delete Inquiry', 'cancel_url': 'inquiry_list', 'active_tab': 'inquiries'})
