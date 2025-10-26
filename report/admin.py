from django.contrib import admin
from .models import *
from django.contrib.auth.admin import UserAdmin
from .models import *

# class CustomUserAdmin(UserAdmin):
#     model = User
#     list_display = ('email', 'first_name', 'last_name', 'is_staff')
#     search_fields = ('email', 'first_name', 'last_name')
#     ordering = ('email',)
#     fieldsets = (
#         (None, {'fields': ('email', 'password')}),
#         ('Personal info', {'fields': ('first_name', 'last_name')}),
#         ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
#         ('Important dates', {'fields': ('last_login',)}),
#     )
#     readonly_fields = ('date_joined',)

from django.contrib import admin
from django.contrib.auth.hashers import make_password
from .models import Users

@admin.register(Users)
class UsersAdmin(admin.ModelAdmin):
    list_display = ('id', 'email', 'username', 'usertype', 'staffid')
    search_fields = ('username', 'email')
    readonly_fields = ('id',)

    def save_model(self, request, obj, form, change):
        """
        Automatically hash plain-text passwords before saving.
        """
        password = form.cleaned_data.get('password')
        if password and not password.startswith('pbkdf2_'):
            obj.password = make_password(password)
        super().save_model(request, obj, form, change)












@admin.register(Charges)
class ChargesAdmin(admin.ModelAdmin):
    list_display = ('__str__',)  # Add fields you want to display in the list view
    search_fields = ()  # Add fields you want to search by for Charges
    
@admin.register(Clients)
class ClientsAdmin(admin.ModelAdmin):
    list_display = ('firstname', 'lastname', 'phone')  # Display these fields in list view
    search_fields = ('firstname', 'lastname', 'phone')  # Enable search by these fields

# Register all major models for admin

admin.site.register(Accountheads)
admin.site.register(Addressbook)
admin.site.register(Allowance)
admin.site.register(Appointments)
admin.site.register(Appointmenttimeslot)
admin.site.register(Bill)
admin.site.register(Cancelreservation)
admin.site.register(Chargecategories)
admin.site.register(Chargemanager)
admin.site.register(Chargesitemcosting)
admin.site.register(Clentaccount)
admin.site.register(Codegenerationsetting)
admin.site.register(Commandmanager)
admin.site.register(Company)
admin.site.register(Companysettings)
admin.site.register(Customerservices)
admin.site.register(Deletedbill)
admin.site.register(Deletedcharges)
admin.site.register(Departmentitems)
admin.site.register(Departments)
admin.site.register(Discounttypes)
admin.site.register(Expenses)
admin.site.register(Feeschedule)
admin.site.register(Feeschedules)
admin.site.register(Fettytesttable)
admin.site.register(Finishmaterialwastelog)
admin.site.register(Finishmaterialwastelogmanager)
admin.site.register(Formcommands)
admin.site.register(Hotelsettings)
admin.site.register(Ingredients)
admin.site.register(Inventorycategory)
admin.site.register(Inventoryunits)
admin.site.register(Iteminventory)
admin.site.register(Itemordered)
admin.site.register(Itemrequisitionmanager)
admin.site.register(Items)
admin.site.register(Loanadvancepayment)
admin.site.register(Locations)
admin.site.register(Managelist)
admin.site.register(Managelistcategory)
admin.site.register(Menucosting)
admin.site.register(Reporttable)
admin.site.register(Stays)


