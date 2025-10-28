
from rest_framework.decorators import api_view
from rest_framework.response import Response
from decimal import Decimal
import requests
from .models import ClientWallet

SERVER_URL = "http://127.0.0.1:8080/server_apis/transaction/"

@api_view(['POST'])
def client_payment(request):
    account_no = request.data.get("account_no")
    amount = request.data.get("amount")

    resp = requests.post(SERVER_URL, json={"account_no": account_no, "amount": float(amount)})
    data = resp.json()
    status = data['status']


    wallet, _ = ClientWallet.objects.get_or_create(account_no=account_no, defaults={'client_balance': 1000})
    if status == 'success':
        wallet.client_balance -= Decimal(amount)
        wallet.save()
    elif status == "failed_after":

        wallet.client_balance -= amount
        wallet.save()

    elif status == "failed_before":

        pass

    return Response({
        "status": status,
        "server_balance": data.get('server_balance'),
        "client_balance": float(wallet.client_balance)
    })

