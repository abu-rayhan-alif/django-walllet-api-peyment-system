from django.db import models

class AccountDetails(models.Model):
    id = models.AutoField(primary_key=True)
    account_name = models.CharField(max_length=100)
    total_balance = models.DecimalField(decimal_places=2, max_digits=20)
    withdrawal_balance = models.DecimalField(decimal_places=2, max_digits=20)
    account_no = models.CharField(max_length=20, unique=True)
