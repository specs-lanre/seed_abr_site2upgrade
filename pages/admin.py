from django.contrib import admin
from .models import AccountCreation

# Register your models here.

@admin.register(AccountCreation)
class AccountCreationAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'firstname',
        'lastname',
        'account_type',
        'deposit',   # ✅ FIXED
        'email',
    )

    list_editable = ('deposit',)  # ✅ FIXED


