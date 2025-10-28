from django.contrib import admin
from .models import ClientWallet

@admin.register(ClientWallet)
class ClientWalletAdmin(admin.ModelAdmin):
    list_display = ('account_no', 'client_balance')
    search_fields = ('account_no',)
