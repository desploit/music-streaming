from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Music

class UserAdmin(BaseUserAdmin):
    # Fields to display in admin list view
    list_display = ('username', 'firstname', 'lastname', 'role', 'is_staff', 'is_active')
    
    # Filters on right sidebar
    list_filter = ('role', 'is_staff', 'is_active', 'is_superuser')
    
    # Fields available in add/edit forms
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal info', {'fields': ('firstname', 'lastname', 'phonenumber', 'profile_picture')}),
        ('Permissions', {'fields': ('role', 'is_staff', 'is_active', 'is_superuser', 'groups', 'user_permissions')}),
    )
    
    # Fields when creating a new user from admin
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'firstname', 'lastname', 'phonenumber', 'profile_picture', 'password1', 'password2', 'role', 'is_staff', 'is_active', 'is_superuser')}
        ),
    )
    
    search_fields = ('username', 'firstname', 'lastname', 'phonenumber')
    ordering = ('username',)
    filter_horizontal = ('groups', 'user_permissions',)

# Register your custom User model with UserAdmin
admin.site.register(User, UserAdmin)
admin.site.register(Music)
