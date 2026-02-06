from django.contrib import admin
#import the Todos model
from .models import Todo
# Register your models here.


admin.site.register(Todo)