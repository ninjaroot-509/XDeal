from rest_framework import routers
from .api import *
from django.urls import path
from django.conf.urls import url
from django.views.decorators.csrf import csrf_exempt
from .views import *
router = routers.DefaultRouter() 
router.register('wallet-transaction', WalletTransactionViewSet, 'wallet_transaction' )
# router.register('wallet', WalletViewSet, 'wallet' )
# router.register('profile', ProfileViewSet, 'profile' )
# router.register('retrait', RetraitViewSet, 'retrait' )
# router.register(r'depot', WalletRequestedViewSet, 'depot')

urlpatterns = [
    url(r'^profile/$', ProfileUpdateView.as_view()),
    url(r'^depot/$', WalletFormView.as_view()),
    url(r'^retrait/$', RetraitView.as_view()),
    url(r'^wallet/$', WalletView.as_view()),
    path('trasaction/success/', MoncashView.as_view()),
]

urlpatterns += router.urls

