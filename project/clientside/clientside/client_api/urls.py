from django.urls import path
from .views import client_payment
urlpatterns = [

    path('api/client_payment/', client_payment, name='client_payment'),
]
