
from django.urls import path
from .views import TransactionView,CreateAccountView

urlpatterns = [
    path('transaction/', TransactionView.as_view(), name="transaction"),
    path("create-account/", CreateAccountView.as_view(), name="create-account"),
]
