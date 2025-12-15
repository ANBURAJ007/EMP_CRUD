
from django.contrib import admin
from django.urls import path
from .import views
from django.urls import path
from . import views

urlpatterns = [
    path('form/', views.employee_form, name='employee_insert'),# get and post request for insert operation
    path('list/', views.employee_list, name='employee_list'),# get request ot retrive & display all records
    path('<int:id>/', views.employee_form,name='employee_update'), # get and post requset for update operation
    path('delete/<int:id>/',views.employee_delete,name='employee_delete'),
]
