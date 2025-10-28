
from rest_framework import serializers

class PaymentSerializer(serializers.Serializer):
    account_no = serializers.CharField()
    amount = serializers.DecimalField(max_digits=20, decimal_places=2)
