from django.db import models

class ClientWallet(models.Model):
    account_no = models.CharField(max_length=20, unique=True)
    client_balance = models.DecimalField(max_digits=20, decimal_places=2, default=0)
