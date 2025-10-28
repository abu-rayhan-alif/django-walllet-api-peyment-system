
from .serializers import AccountSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import AccountDetails

class CreateAccountView(APIView):
    def get(self, request):
        acc, created = AccountDetails.objects.get_or_create(
            account_no="5678",
            defaults={
                "account_name": "Test Account 5678",
                "total_balance": 10000,
                "withdrawal_balance": 0
            }
        )
        return Response({
            "status": "account created" if created else "account already exists",
            "account_no": acc.account_no
        })

class TransactionView(APIView):
    def post(self, request):
        serializer = AccountSerializer(data=request.data)
        if serializer.is_valid():
            account_no = serializer.validated_data['account_no']
            amount = serializer.validated_data['amount']

            try:
                account = AccountDetails.objects.get(account_no=account_no)
            except AccountDetails.DoesNotExist:
                return Response({"error": "Account not found"}, status=status.HTTP_404_NOT_FOUND)

            #(any test account)
            if account.account_no == "5678":
                remainder = int(amount) % 3

                if remainder == 0:  # success
                    account.total_balance -= amount
                    account.withdrawal_balance += amount
                    account.save()
                    return Response({
                        "status": "success",
                        "server_balance": float(account.total_balance)
                    })

                elif remainder == 1:  # fail_before
                    return Response({
                        "status": "failed_before",
                        "server_balance": float(account.total_balance)
                    })

                elif remainder == 2:  # fail_after
                    # server unchanged
                    return Response({
                        "status": "failed_after",
                        "server_balance": float(account.total_balance)
                    })

            return Response({"status": "ignored", "msg": "rules only apply to 123556"})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

"""
{
    "account_no": "5678",
    "amount": 200
}
"""