from django.urls import path
from core import views

urlpatterns = [
    # Public views
    path('', views.home, name='home'),
    path('contact/submit/', views.submit_inquiry, name='submit_inquiry'),

    # Admin Portal views
    path('admin-dashboard/', views.dashboard_home, name='dashboard_home'),
    path('admin-dashboard/login/', views.admin_login, name='admin_login'),
    path('admin-dashboard/logout/', views.admin_logout, name='admin_logout'),

    # Services CRUD
    path('admin-dashboard/services/', views.service_list, name='service_list'),
    path('admin-dashboard/services/add/', views.service_add, name='service_add'),
    path('admin-dashboard/services/edit/<int:id>/', views.service_edit, name='service_edit'),
    path('admin-dashboard/services/delete/<int:id>/', views.service_delete, name='service_delete'),

    # Projects CRUD
    path('admin-dashboard/projects/', views.project_list, name='project_list'),
    path('admin-dashboard/projects/add/', views.project_add, name='project_add'),
    path('admin-dashboard/projects/edit/<int:id>/', views.project_edit, name='project_edit'),
    path('admin-dashboard/projects/delete/<int:id>/', views.project_delete, name='project_delete'),

    # Testimonials CRUD
    path('admin-dashboard/testimonials/', views.testimonial_list, name='testimonial_list'),
    path('admin-dashboard/testimonials/add/', views.testimonial_add, name='testimonial_add'),
    path('admin-dashboard/testimonials/edit/<int:id>/', views.testimonial_edit, name='testimonial_edit'),
    path('admin-dashboard/testimonials/delete/<int:id>/', views.testimonial_delete, name='testimonial_delete'),

    # Inquiries management
    path('admin-dashboard/inquiries/', views.inquiry_list, name='inquiry_list'),
    path('admin-dashboard/inquiries/toggle-read/<int:id>/', views.inquiry_toggle_read, name='inquiry_toggle_read'),
    path('admin-dashboard/inquiries/delete/<int:id>/', views.inquiry_delete, name='inquiry_delete'),
]
