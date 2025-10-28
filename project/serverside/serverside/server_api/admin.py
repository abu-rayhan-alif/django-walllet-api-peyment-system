from django.contrib import admin
from .models import *

class AccountDetailsAdmin(admin.ModelAdmin):
    list_display = ('id', 'account_name', 'total_balance','withdrawal_balance')

admin.site.register(AccountDetails, AccountDetailsAdmin)