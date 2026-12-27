from rest_framework import routers
from .api import *
from django.urls import path
from django.urls import re_path
from django.views.decorators.csrf import csrf_exempt
from .views import *
router = routers.DefaultRouter() 
router.register('wallet-transaction', WalletTransactionViewSet, 'wallet_transaction' )
router.register('cate-produits', CategoryProdViewSet, 'cate-produits' )
router.register('cate-boutiques', CategoryStoreViewSet, 'cate-boutiques' )
router.register('cate-works', CategoryWorkViewSet, 'cate-works' )
router.register('produits', ItemViewSet, 'produits' )
router.register('boutiques', BoutiqueViewSet, 'boutiques' )
# router.register('produits-deal', BidProViewSet, 'produits-deal' )
# router.register('works-deal', BidWorkViewSet, 'works-deal' )
router.register('live-produit-deal', LiveBidProViewSet, 'live-produit-deal' )
router.register('live-work-deal', LiveBidWorkViewSet, 'live-work-deal' )
# router.register('profile', ProfileViewSet, 'profile' )
# router.register('retrait', RetraitViewSet, 'retrait' )
# router.register(r'depot', WalletRequestedViewSet, 'depot')

urlpatterns = [
    re_path(r'^profile/$', ProfileUpdateView.as_view()),
    re_path(r'^deals/$', GlobalBid.as_view()),
    re_path(r'^deal-detail/$', DealDetail.as_view()),
    re_path(r'^new-bid/$', NewBidDetail.as_view()), 
    re_path(r'^depot/$', WalletFormView.as_view()),
    re_path(r'^retrait/$', RetraitView.as_view()),
    re_path(r'^wallet/$', WalletView.as_view()),
    path('trasaction/success/', MoncashView.as_view()),
]

urlpatterns += router.urls

