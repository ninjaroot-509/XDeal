from django.conf import settings
from django.contrib import messages
from django.core.exceptions import ObjectDoesNotExist
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView, View, CreateView, UpdateView, DeleteView
from django.shortcuts import redirect
from django.utils import timezone
from .forms import *
from .models import *
from django.http import HttpResponseRedirect
# from django.shortcuts import render_to_response
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage
from itertools import chain
from operator import attrgetter
from django.views.generic import TemplateView
from django.core.mail import send_mail, BadHeaderError, mail_admins
from django.urls import reverse_lazy, reverse
from django.db.models.signals import post_save
from django.template import Context
from django.template.loader import render_to_string, get_template
from django.utils.html import strip_tags
from django.contrib.auth import authenticate
from django.core.mail import EmailMultiAlternatives
# Create your views here.
import random
import string
import stripe
import moncashify
stripe.api_key = settings.STRIPE_SECRET_KEY
from django.db.models import Q

def terms(request):
    return render(request, 'terms.html')

def faq(request):
    return render(request, 'faq.html')

def filterbyprice(request):
    pro = Item.objects.filter(is_active=True)
    
    if request.GET.get('price_filter') == '1':
        products = pro.order_by('avek_rabe')
        context = {"items": products,}
        return render(request, "shop.html", context)
    
    elif request.GET.get('price_filter') == '2':
        products = pro.order_by('-avek_rabe')
        context = {"items": products,}
        return render(request, "shop.html", context)

def search(request):
    query = request.GET.get('q','')
    items = Item.objects.filter(is_active=True)
    #The empty string handles an empty "request"
    if query:
        queryset = (Q(title__icontains=query))|(Q(boutique__name__icontains=query))
        results = Item.objects.filter(queryset).distinct()
    else:
       results = []
    return render(request, 'search.html', {'results':results, 'query':query, 'items':items})
    
def before_vend(request):
    if request.user.is_authenticated:
        boutikpam = Boutique.objects.filter(author=request.user, label='O')
        if boutikpam.exists():
            return redirect('core:addboutiks')
        else:
            return render(request, 'bevend.html', {})
    else:
        return render(request, 'bevend.html', {})

def indexpam(request):
    return render(request, '500.html')

def aide(request):
    return render(request, 'faq.html')

@login_required
def myboutiks(request):
    boutiks = Boutique.objects.filter(author=request.user)
    return render(request, 'sellers/myboutiks.html', {'boutiks':boutiks})

@login_required
def myproducts(request):
    items = Item.objects.filter(author=request.user)
    return render(request, 'sellers/myprods.html', {'items':items})

@login_required
def depot_list(request):
    wallets = WalletTransac.objects.filter(user=request.user)
    return render(request, 'sellers/depot_list.html', {'wallets':wallets})

@login_required
def retrait_list(request):
    retraits = Retrait.objects.filter(user=request.user)
    return render(request, 'sellers/retrait_list.html', {'retraits':retraits})

def boutiks(request):
    boutiks = Boutique.objects.filter(is_active=True)
    return render(request, 'boutiks.html', {'boutiks': boutiks})

def boutik_detail(request, year, month, day, boutik):
    boutik = get_object_or_404(Boutique, slug=boutik)
    items = boutik.items.filter(is_active=True)
    
    return render(request,
        'boutik_detail.html',
        {'boutik': boutik,
        'items': items
        })
    
    
class AddBoutikView(LoginRequiredMixin, CreateView):
    model = Boutique
    success_url = reverse_lazy('core:myprods')
    template_name = 'sellers/addboutiks.html'
    form_class = BoutikForm
    
    def form_valid(self, form):
        form.instance.author = self.request.user
        # new_boutique = Boutique.objects.get(pk=self.kwargs['pk'])
        subject = "%s a creer une nouvelle boutique" % form.instance.author.username
        message = "itilizate %s vient juste de creer une boutique(%s)." % (form.instance.author.username, form.instance.name)
        mail_admins(subject, message)
        from_email = settings.EMAIL_HOST_USER
        to_email = [form.instance.author.email]
        send_mail("boutik ou a kreye avek sikse", "boutik ou a kreye avek sikse, nan lide pou HTbonmache sekirize acha ak vant sou platfom nan, ou dwe reponn ak tout regleman ki t prezante yo, ki donk pouw boutik ou an affiche, ou dwe tann akor administrasyon an, nan mwens 24h si ou reponn ak tout reg poze yo boutik ou a ap afiche san ke sote, \n Merci, HTbonmache.",from_email, to_email, fail_silently=False)

        return super().form_valid(form)

    def test_func(self):
        boutik = self.get_object()
        if self.request.user == boutik.author:
            return True
        return False

class BoutikUpdateView(LoginRequiredMixin, UpdateView):
    model = Boutique
    template_name = 'sellers/addboutiks.html'
    success_url = reverse_lazy('core:myboutiks')
    form_class = BoutikForm

    def form_valid(self, form):
        form.instance.author = self.request.user
        
        # new_boutique = Boutique.objects.get(pk=self.kwargs['pk'])
        subject = "%s fek modifye boutik li kise (%s)" % (form.instance.author.username, form.instance.name)
        message = "itilizate %s fek modifye boutik li kise (%s)." % (form.instance.author.username, form.instance.name)
        mail_admins(subject, message)
        from_email = settings.EMAIL_HOST_USER
        to_email = [form.instance.author.email]
        msg_user = "ou fek sot modifye boutik ou (%s)" % form.instance.name
        send_mail("boutik ou a modifye avek sikse.", msg_user,from_email, to_email, fail_silently=False)

        return super().form_valid(form)

    def test_func(self):
        boutik = self.get_object()
        if self.request.user == boutik.author:
            return True
        return False
    # def get_queryset(self):
    #     queryset = super().get_queryset()
    #     return queryset.filter(author=self.request.user)

class BoutikDeleteView(LoginRequiredMixin, DeleteView):
    template_name = 'boutik_delete.html'
    model = Boutique
    success_url = reverse_lazy('core:myboutiks')

    def form_valid(self, form):
        form.instance.author = self.request.user
        # new_product = self.get_object()
        
        subject = "%s fek eface boutik li kise (%s)" % (form.instance.author.username, form.instance.name)
        message = "itilizate %s fek eface boutik li kise (%s)." % (form.instance.author.username, form.instance.name)
        mail_admins(subject, message)
        from_email = settings.EMAIL_HOST_USER
        to_email = [form.instance.author.email]
        msg_user = "ou fek sot eface boutik ou (%s)" % form.instance.name
        send_mail("boutik ou a eface avek sikse.", msg_user,from_email, to_email, fail_silently=False)

        return super().form_valid(form)
    
class AddProductView(LoginRequiredMixin, CreateView):
    model = Item
    template_name = 'sellers/addproducts.html'
    form_class = ItemForm
    success_url = reverse_lazy('core:myboutiks')
    
    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

    def form_valid(self, form):
        form.instance.author = self.request.user
        # new_product = self.get_object()
        
        subject = "%s fek ajoute yon nouvo pwodwi kise (%s)" % (form.instance.author.username, form.instance.title)
        message = "itilizate %s fek ajoute yon nouvo pwodwi (%s) nan boutik li kise (%s)." % (form.instance.author.username, form.instance.title, form.instance.boutique.name)
        mail_admins(subject, message)
        from_email = settings.EMAIL_HOST_USER
        to_email = [form.instance.author.email]
        user_message = "pwodwi ou a kise (%s) fek ajoute nan boutik ou (%s) avek sikse" % (form.instance.title, form.instance.boutique.name)
        send_mail("ou fek ajoute yon nouvo pwodwi.", user_message, from_email, to_email, fail_silently=False)

        return super().form_valid(form)

    def test_func(self):
        product = self.get_object()
        if self.request.user == product.author:
            return True
        return False
    

class ProductUpdateView(LoginRequiredMixin, UpdateView):
    model = Item
    template_name = 'sellers/addproducts.html'
    success_url = reverse_lazy('core:myprods')
    form_class = ItemForm

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

    def form_valid(self, form):
        form.instance.author = self.request.user
        # new_product = self.get_object()
        # new_product = Item.objects.get(pk=self.kwargs['pk'])
        subject = "%s modifye pwodwi li kise (%s)" % (form.instance.author.username, form.instance.title)
        message = "itilizate %s fek modifye pwodwi li (%s) nan boutik (%s)." % (form.instance.author.username, form.instance.title, form.instance.boutique.name)
        mail_admins(subject, message)
        from_email = settings.EMAIL_HOST_USER
        to_email = [form.instance.author.email]
        user_message = "pwodwi ou a (%s) modifye nan boutik (%s) avek sikse" % (form.instance.title, form.instance.boutique.name)
        send_mail("ou fek sot modifye yon pwodwi", user_message, from_email, to_email, fail_silently=False)
    
        return super().form_valid(form)

    def test_func(self):
        product = self.get_object()
        if self.request.user == product.author:
            return True
        return False


class ProductDeleteView(LoginRequiredMixin, DeleteView):
    template_name = 'product_delete.html'
    model = Item
    success_url = reverse_lazy('core:myprods')
    
    def form_valid(self, form):
        form.instance.author = self.request.user
        
        subject = "%s eface pwodwi li kise (%s)" % (form.instance.author.username, form.instance.title)
        message = "itilizate %s fek eface pwodwi li (%s) nan boutik (%s)." % (form.instance.author.username, form.instance.title, form.instance.boutique.name)
        mail_admins(subject, message)
        from_email = settings.EMAIL_HOST_USER
        to_email = [form.instance.author.email]
        user_message = "pwodwi ou a (%s) eface nan boutik (%s) avek sikse" % (form.instance.title, form.instance.boutique.name)
        send_mail("ou fek sot eface yon pwodwi", user_message, from_email, to_email, fail_silently=False)
    
        return super().form_valid(form)

class ProductDetailView(DetailView):
    model = Item
    template_name = "product-detail.html"
    
    def get_context_data(self, **kwargs):
        context = super(ProductDetailView, self).get_context_data(**kwargs)
        context['items'] = Item.objects.filter(is_active=True)

        return context

@login_required
def wishlist(request):
    items = Wishlist.objects.filter(user = request.user)
    return render(request, 'wishlist.html', {'items':items})

@login_required
def add_to_wishlist(request,slug):
    item = get_object_or_404(Item,slug=slug)
    items = Wishlist.objects.filter(wished_item=item,user = request.user)
    if not items:
        wished_item,created = Wishlist.objects.get_or_create(
            wished_item=item,
            slug = item.slug,
            user = request.user
        )
        messages.info(request, 'pwodwi a ajoute nan lis favori ou yo avek sikse')
    else:
        messages.info(request, 'pwodwi sila a gentan ajoute nan lis favori ou yo')
    return redirect('core:home')

@login_required
def remove_to_wishlist(request,slug):
    item = get_object_or_404(Item,slug=slug)
    items = Wishlist.objects.filter(wished_item=item,user = request.user)
    if items:
        wished_item = Wishlist.objects.get(
            wished_item=item,
            slug = item.slug,
            user = request.user,
        ).delete()
        messages.info(request, 'pwodwi a retire nan lis favori ou yo avek sikse')
    else:
        messages.info(request, 'pwodwi sila a pa egziste nan lis favori ou yo')
    return redirect('core:favorite')

@login_required
def profile(request):
    retrait_total = Retrait.objects.filter(user=request.user).aggregate(sum_all=Sum('montant')).get('sum_all')
    return render(request, 'sellers/profile.html', {'retrait_total':retrait_total,})

class ProfileUpdateView(LoginRequiredMixin, TemplateView):
    user_form = UserForm
    profile_form = ProfileForm
    template_name = 'sellers/profile_update.html'

    def post(self, request):

        post_data = request.POST or None
        file_data = request.FILES or None

        user_form = UserForm(post_data, instance=request.user)
        profile_form = ProfileForm(post_data, file_data, instance=request.user.profile)

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'pwofil ou modifye avek sikse')
            return HttpResponseRedirect(reverse_lazy('core:profile'))

        context = self.get_context_data(
                                        user_form=user_form,
                                        profile_form=profile_form
                                    )

        return self.render_to_response(context)     

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)


def contact(request):
    if request.method == 'POST':
        f = ContactusForm(request.POST)
        if f.is_valid():
            name = f.cleaned_data['name']
            sender = f.cleaned_data['email']
            subject = "{}:{}, fek kontakte Administrasyon an".format(name, sender)
            message = "Subject: {}\n\nMessage: {}".format(f.cleaned_data['subject'], f.cleaned_data['message'])
            mail_admins(subject, message)
            f.save()
            messages.info(request, "mesaj ou a ale avek sikse")
            return redirect('core:contact')
    else:
        f = ContactusForm()
    return render(request, 'contact.html', {'form': f})


def about(request):
    return render(request, 'about.html')

class CheckoutView(LoginRequiredMixin, View):
    def get(self, *args, **kwargs):
        try:
            order = Order.objects.get(user=self.request.user, ordered=False)
            form = CheckoutForm()
            context = {
                'form': form,
                'couponform': CouponForm(),
                'order': order,
                'DISPLAY_COUPON_FORM': True
            }
            return render(self.request, "checkout.html", context)

        except ObjectDoesNotExist:
            messages.info(self.request, "dezole, ou pa gen okenn komand aktif sou sistem nan")
            return redirect("core:checkout")

    def post(self, *args, **kwargs):
        form = CheckoutForm(self.request.POST or None)
        try:
            order = Order.objects.get(user=self.request.user, ordered=False)
            print(self.request.POST)
            if form.is_valid():
                prenom = form.cleaned_data.get('prenom')
                nom = form.cleaned_data.get('nom')
                id_type = form.cleaned_data.get('id_type')
                id_number = form.cleaned_data.get('id_number')
                quartier_addresse = form.cleaned_data.get('quartier_addresse')
                apartement_addresse = form.cleaned_data.get('apartement_addresse')
                city = form.cleaned_data.get('city')
                # add functionality for these fields
                payment_option = form.cleaned_data.get('payment_option')
                # captcha = form.cleaned_data.get('captcha')
                billing_address = BillingAddress(
                    user=self.request.user,
                    quartier_addresse=quartier_addresse,
                    apartement_addresse=apartement_addresse,
                    city=city,
                    prenom=prenom,
                    nom=nom,
                    id_type=id_type,
                    id_number=id_number,
                    address_type='B'
                )
                billing_address.save()
                order.billing_address = billing_address
                order.save()
 
                # add redirect to the selected payment option
                livraison = LivraisonStaff.objects.filter(zone=order.billing_address.city)
                if livraison:
                    if payment_option == 'P':
                        return redirect('core:payment_cc')
                    elif payment_option == 'C':
                        return redirect('core:payment_cc')
                    elif payment_option == 'M':
                        return redirect('core:payment_moncash')
                    elif payment_option == 'B':
                        return redirect('core:payment_bous')
                    else:
                        messages.warning(self.request, "dezole, mwayen de peman ou an envalid!!!")
                        return redirect('core:checkout')
                else:
                    messages.warning(request, "Erreur de transaction, livraison pas disponible pour le moment ou dans votre region")
                    return redirect('core:home')
            else:
                messages.warning(self.request, "error, verifye si tout chan yo ranpli!!!")
                return redirect('core:checkout')
        except ObjectDoesNotExist:
            messages.error(self.request, "dezole, ou pa gen okenn komand aktif sou sistem nan")
            return redirect("core:order-summary",)

from django.db.models import F
import datetime

@login_required
def payment_bous(request):
    re_user = request.user
    order = Order.objects.get(user=request.user, ordered=False)
    order_id = order.id
    prix = int(order.get_total())
    transaction_id = create_ref_code()
    if request.user.wallet.montant >= prix:
        livraison = LivraisonStaff.objects.filter(zone=order.billing_address.city)
        if livraison.exists():
            ordob = Order.objects.get(user=re_user,ordered=False).items.all()
            Wallet.objects.filter(user=re_user).update(montant=F('montant') - prix)
            for i in ordob:
                Item.objects.filter(author=i.item.author, pk=i.item.pk).update(quantiter_disponible=F('quantiter_disponible') - i.quantity)
                if i.item.avek_rabe:
                    ItemSale.objects.create(author=i.item.author,nom=order.billing_address.nom,prenom=order.billing_address.prenom,id_type=order.billing_address.id_type,id_number=order.billing_address.id_number,client=re_user, code=transaction_id,title=i.item.title,quantiter=i.quantity,etat=i.item.etat,image=i.item.image,price=i.item.avek_rabe * i.quantity)
                    if i.item.avek_rabe > 50 and i.item.avek_rabe < 250:
                        Wallet.objects.filter(user=i.item.author).update(montant=F('montant') + i.item.avek_rabe - 4)
                        WalletTransac.objects.create(user=i.item.author, montant=i.item.avek_rabe - 4)
                    elif i.item.avek_rabe > 250:
                        pourcentage = 100 - round(((i.item.avek_rabe - 2) / i.item.avek_rabe) * 100)
                        WalletTransac.objects.create(user=i.item.author, montant=i.item.avek_rabe - pourcentage)
                        Wallet.objects.filter(user=i.item.author).update(montant=F('montant') + i.item.avek_rabe - pourcentage)
                    else:
                        WalletTransac.objects.create(user=i.item.author, montant=i.item.avek_rabe)
                        Wallet.objects.filter(user=i.item.author).update(montant=F('montant') + i.item.avek_rabe)
                else:
                    ItemSale.objects.create(author=i.item.author,nom=order.billing_address.nom,prenom=order.billing_address.prenom,id_type=order.billing_address.id_type,id_number=order.billing_address.id_number,client=re_user, code=transaction_id,title=i.item.title,quantiter=i.quantity,etat=i.item.etat,image=i.item.image,price=i.item.prix * i.quantity)
                    if i.item.prix > 50 and i.item.prix < 250:
                        Wallet.objects.filter(user=i.item.author).update(montant=F('montant') + i.item.prix - 4)
                        WalletTransac.objects.create(user=i.item.author, montant=i.item.prix - 4)
                    elif i.item.prix > 250:
                        pourcentage = 100 - round(((i.item.avek_rabe - 2) / i.item.prix) * 100)
                        WalletTransac.objects.create(user=i.item.author, montant=i.item.prix - pourcentage)
                        Wallet.objects.filter(user=i.item.author).update(montant=F('montant') + i.item.prix - pourcentage)
                    else:
                        WalletTransac.objects.create(user=i.item.author, montant=i.item.prix)
                        Wallet.objects.filter(user=i.item.author).update(montant=F('montant') + i.item.prix)
            payment = Payment()
            payment.charge_id = transaction_id
            payment.user = request.user
            payment.amount = order.get_total()
            payment.save()
            # assign the payment to the order
            order.ordered = True
            order.payer = True
            order.payment = payment
            # TODO : assign ref code
            order.ref_code = transaction_id
            order.save()
            
            date_now = datetime.datetime.now()
            livraison = LivraisonStaff.objects.get(zone=order.billing_address.city)
            product = Order.objects.get(user=re_user,ordered=True,ref_code=transaction_id)
            from_email = settings.EMAIL_HOST_USER
            to_email = [livraison.email]
            data = {
                'livraison': livraison,
                'user': re_user,
                'product': product,
                'order': order,
                'date_now':date_now
            }
    
            html_content = render_to_string('sellers/livrezon.html', data)
            text_content = strip_tags(html_content)
    
            # create the email, and attach the HTML version as well.
            msg1 = EmailMultiAlternatives("vous avez une livraison a effectuer", text_content, from_email, to_email)
            msg1.attach_alternative(html_content, "text/html")
            msg1.send(fail_silently=False)
            
            #vendeur
            for i in Order.objects.get(user=re_user,ordered=True,ref_code=transaction_id).items.all():
                subjectvend = "hello %s, (ventes!!!)" % i.item.author.username
                send_mail(subjectvend, "Vous venez de vendre quelques produits, veuillez connectez afin de voir le produit vendu \n Assurez vous que les produits sont tous disponible pour les livraisons. \n Merci, HTbonmache!.",from_email, [i.item.author.email], fail_silently=False)
            #clients
            html_contentclient = render_to_string('sellers/livrezon.html', data)
            text_contentclient = strip_tags(html_contentclient)
    
            # create the email, and attach the HTML version as well.
            msg1 = EmailMultiAlternatives("Commande validee", text_contentclient, from_email, [re_user.email])
            msg1.attach_alternative(html_contentclient, "text/html")
            msg1.send(fail_silently=False)
            
            
            html_content_admin = render_to_string('sellers/livrezonadmin.html', data)
            text_content_admin = strip_tags(html_content_admin)
    
            # create the email, and attach the HTML version as well.
            mail_admins("livraison disponible", text_content_admin, html_message=html_content_admin)
            messages.success(request, "transaction reussi, un mail vous a ete envoyer")
        else:
            messages.error(request, "Erreur de transaction, livraison pas disponible pour le moment ou dans votre region.")
        return redirect('core:home')
    else:
        messages.error(request, "Vous n'avez pas assez de credit, veuillez ajouter et reesayer a nouveau")
        return redirect('core:home')

from time import gmtime, strftime
@login_required
def wallet_cash(request):
    if request.method == 'POST':
        password = request.POST['password']
        user = authenticate(request, username=request.user.username, password=password)
        if user is not None:
            # this user is valid, do what you want to do
            print("Success")
            montant = int(request.POST['montant'])
            moncash_numero = int(request.POST['moncash_numero'])
            wallet = Wallet.objects.get(user=request.user)
            if wallet.montant >= montant:
                transaction1 = Wallet.objects.filter(user=request.user).update(montant=F('montant') - montant)
                Retrait.objects.create(user=request.user,montant=montant)
                # retraits = Retrait.objects.get(user=request.user)
                from_email = settings.EMAIL_HOST_USER
                to_email = [request.user.email]
                # date_n = strftime("%Y-%m-%d %H:%M:%S", gmtime())
                subject = strftime("%Y-%m-%d %H:%M:%S", gmtime())
                messageadmin = "L'utilisateur %s veut faire un retrait de (%s Gourdes) a son compte moncash (%s) \n veuillez etre sure apres chaque retrait envoyer \n que vous activerez le button envoyer en True" % (request.user.username, montant, moncash_numero)
                message = "Bonjour %s \n si tu recois se mail c'est que vous avez effectuer un retrait \n l'administration est deja mis au courant il vous le feras d'ici peut \n votre montant et numero de moncash que vous avez configurer sont les suivants (%s Gourdes sur se numero %s) \n Merci de patiente!!" % (request.user.username, montant, moncash_numero)
                mail_admins(subject, messageadmin)
                send_mail(subject, message, from_email, to_email, fail_silently=False)
                messages.success(request, "la requette a ete reussi, un mail vous a ete envoyer")
                return redirect('core:profile')
            else:
                 messages.error(request, "Votre compte est insuffisante")
        else:
            messages.error(request, "Mode de passe incorect")
    return render(request, 'sellers/retrait.html')

@login_required
def wallet_cash_send(request):
    if request.method == 'POST':
        montant = int(request.POST['montant'])
        order_id = create_ref_code()
        moncash = moncashify.API(settings.MONCASH_CLIENT_ID, settings.MONCASH_SECRET_KEY, debug=False)
        payment = moncash.payment(order_id, montant)
        Order.objects.filter(user=request.user).delete()
        return HttpResponseRedirect(payment.redirect_url)
    return render(request, 'sellers/depot.html')

@login_required
def itemsale(request):
    items = ItemSale.objects.filter(author=request.user)
    return render(request, 'sellers/itemsale.html', {'items':items})

def create_ref_code():
    prefix = 'HTB-'
    # return ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return prefix + ''.join(random.choices(string.digits, k=5))


def payment_moncash(request):
    debug=True
    order = Order.objects.get(user=request.user, ordered=False)
    livraison = LivraisonStaff.objects.filter(zone=order.billing_address.city)
    if livraison:
        moncash = moncashify.API(settings.MONCASH_CLIENT_ID, settings.MONCASH_SECRET_KEY, debug=False)
        order_id = order.id
        prix = int(order.get_total())
        payment = moncash.payment(order_id, prix)
        return redirect(payment.redirect_url)
    else:
        messages.warning(request, "Erreur de transaction, livraison pas disponible pour le moment ou dans votre region")
        return redirect('core:home')


def moncash_p_done(request):
    if request.method == 'GET':
        re_user = request.user
        commande = Order.objects.filter(user=re_user,ordered=False)
        transaction_id_moncash = request.GET['transactionId']
        if commande:
            order = Order.objects.get(user=re_user, ordered=False)
            order_id = order.id
            transaction_id = create_ref_code()
            moncash = moncashify.API(settings.MONCASH_CLIENT_ID, settings.MONCASH_SECRET_KEY, debug=False)
            transaction = moncash.transaction_details_by_order_id(order_id)
            if transaction:
                ordob = Order.objects.get(user=re_user,ordered=False).items.all()
                for i in ordob:
                    Item.objects.filter(author=i.item.author, pk=i.item.pk).update(quantiter_disponible=F('quantiter_disponible') - i.quantity)
                    if i.item.avek_rabe:
                        ItemSale.objects.create(author=i.item.author,nom=order.billing_address.nom,prenom=order.billing_address.prenom,id_type=order.billing_address.id_type,id_number=order.billing_address.id_number,client=re_user, code=transaction_id,title=i.item.title,quantiter=i.quantity,etat=i.item.etat,image=i.item.image,price=i.item.avek_rabe * i.quantity)
                        if i.item.avek_rabe > 50 and i.item.avek_rabe < 250:
                            Wallet.objects.filter(user=i.item.author).update(montant=F('montant') + i.item.avek_rabe - 4)
                            WalletTransac.objects.create(user=i.item.author, montant=i.item.avek_rabe - 4)
                        elif i.item.avek_rabe > 250:
                            pourcentage = 100 - round(((i.item.avek_rabe - 2) / i.item.avek_rabe) * 100)
                            WalletTransac.objects.create(user=i.item.author, montant=i.item.avek_rabe - pourcentage)
                            Wallet.objects.filter(user=i.item.author).update(montant=F('montant') + i.item.avek_rabe - pourcentage)
                        else:
                            WalletTransac.objects.create(user=i.item.author, montant=i.item.avek_rabe)
                            Wallet.objects.filter(user=i.item.author).update(montant=F('montant') + i.item.avek_rabe)
                    else:
                        ItemSale.objects.create(author=i.item.author,nom=order.billing_address.nom,prenom=order.billing_address.prenom,id_type=order.billing_address.id_type,id_number=order.billing_address.id_number,client=re_user, code=transaction_id,title=i.item.title,quantiter=i.quantity,etat=i.item.etat,image=i.item.image,price=i.item.prix * i.quantity)
                        if i.item.prix > 50 and i.item.prix < 250:
                            Wallet.objects.filter(user=i.item.author).update(montant=F('montant') + i.item.prix - 4)
                            WalletTransac.objects.create(user=i.item.author, montant=i.item.prix - 4)
                        elif i.item.prix > 250:
                            pourcentage = 100 - round(((i.item.avek_rabe - 2) / i.item.prix) * 100)
                            WalletTransac.objects.create(user=i.item.author, montant=i.item.prix - pourcentage)
                            Wallet.objects.filter(user=i.item.author).update(montant=F('montant') + i.item.prix - pourcentage)
                        else:
                            WalletTransac.objects.create(user=i.item.author, montant=i.item.prix)
                            Wallet.objects.filter(user=i.item.author).update(montant=F('montant') + i.item.prix)
                payment = Payment()
                payment.charge_id = transaction_id_moncash
                payment.user = request.user
                payment.amount = order.get_total()
                payment.save()
                # assign the payment to the order
                order.ordered = True
                order.payer = True
                order.payment = payment
                # TODO : assign ref code
                order.ref_code = transaction_id
                order.save()
                
                date_now = datetime.datetime.now()
                livraison = LivraisonStaff.objects.get(zone=order.billing_address.city)
                product = Order.objects.get(user=re_user,ordered=True,ref_code=transaction_id)
                from_email = settings.EMAIL_HOST_USER
                to_email = [livraison.email]
                data = {
                    'livraison': livraison,
                    'user': re_user,
                    'product': product,
                    'order': order,
                    'date_now':date_now
                }
        
                html_content = render_to_string('sellers/livrezon.html', data)
                text_content = strip_tags(html_content)
        
                # create the email, and attach the HTML version as well.
                msg1 = EmailMultiAlternatives("vous avez une livraison a effectuer", text_content, from_email, to_email)
                msg1.attach_alternative(html_content, "text/html")
                msg1.send(fail_silently=False)
                
                #vendeur
                for i in Order.objects.get(user=re_user,ordered=True,ref_code=transaction_id).items.all():
                    subjectvend = "hello %s, (ventes!!!)" % i.item.author.username
                    send_mail(subjectvend, "Vous venez de vendre quelques produits, veuillez connectez afin de voir le produit vendu \n assurez vous que les produits sont tous disponible pour les livraisons",from_email, [i.item.author.email], fail_silently=False)
                #clients
                html_contentclient = render_to_string('sellers/livrezon.html', data)
                text_contentclient = strip_tags(html_contentclient)
        
                # create the email, and attach the HTML version as well.
                msg1 = EmailMultiAlternatives("Commande validee", text_contentclient, from_email, [re_user.email])
                msg1.attach_alternative(html_contentclient, "text/html")
                msg1.send(fail_silently=False)
                
                
                html_content_admin = render_to_string('sellers/livrezonadmin.html', data)
                text_content_admin = strip_tags(html_content_admin)
        
                # create the email, and attach the HTML version as well.
                mail_admins("livraison disponible", text_content_admin, html_message=html_content_admin)
            messages.success(request, "transaction reussi, un mail vous a ete envoyer")
        else:
            moncash = moncashify.API(settings.MONCASH_CLIENT_ID, settings.MONCASH_SECRET_KEY, debug=False)
            transac = moncash.transaction_details_by_transaction_id(transaction_id_moncash)
            if transac:
                transaction = Wallet.objects.filter(user=re_user).update(montant=F('montant') + transac["payment"]["cost"])
                WalletTransac.objects.create(user=re_user, montant=transac["payment"]["cost"])
                if transaction:
                    wallet = Wallet.objects.get(user=request.user)
                    from_email = settings.EMAIL_HOST_USER
                    to_email = [request.user.email]
                    subject = "Recharge reussi le %s" % wallet.date
                    messageadmin = "L'utilisateur %s vient juste de faire une transaction de %s gourdes depuis son compte moncash a son Portefeuille" % (wallet.user.username, request.user.wallet.montant)
                    message = "hello %s \n vous venez d'effectuer une transaction de %s gourdes depuis votre compte moncash a votre Portefeuille sur BusHaiti, \n BusHaiti, Merci!!." % (wallet.user.username, request.user.wallet.montant)
                    mail_admins(subject, messageadmin)
                    send_mail(subject, message, from_email, to_email, fail_silently=False)
                    messages.success(request, "transaction reussi, un mail vous a ete envoyer")
                    return redirect('profile')
                else:
                    messages.error(request, "une erreur s'est produite, la requette a echoue")
                    return redirect('profile')
            else:
                messages.warning(request, "Erreur de transaction, le depot n'a pas été effectué!!")
                return redirect('profile')
    return redirect('core:home')

def moncash_p_error(request):
    message = "payment echoue"
    return HttpResponse(message)

from paypal.standard.forms import PayPalPaymentsForm
from django.views.decorators.csrf import csrf_exempt

def payment_paypal(request):
    order = Order.objects.get(user=request.user, ordered=False)
    order_id = order.id
    return render(request, 'payment-p.html', {'order': order})

@csrf_exempt
def payment_p_done(request):
    body = json.loads(request.body)
    order = Order.objects.get(user=request.user, ordered=False, id=body['orderID'])
    ordob = Order.objects.get(user=re_user,ordered=False).items.all()
    for i in ordob:
        Item.objects.filter(author=i.item.author, pk=i.item.pk).update(quantiter_disponible=F('quantiter_disponible') - i.quantity)
        if i.item.avek_rabe:
            ItemSale.objects.create(author=i.item.author,nom=order.billing_address.nom,prenom=order.billing_address.prenom,id_type=order.billing_address.id_type,id_number=order.billing_address.id_number,client=re_user, code=transaction_id,title=i.item.title,quantiter=i.quantity,etat=i.item.etat,image=i.item.image,price=i.item.avek_rabe)
            if i.item.avek_rabe > 50 and i.item.avek_rabe < 250:
                Wallet.objects.filter(user=i.item.author).update(montant=i.item.avek_rabe - 4)
                WalletTransac.objects.create(user=i.item.author, montant=i.item.avek_rabe)
            elif i.item.avek_rabe > 250:
                pourcentage = 100 - round(((i.item.avek_rabe - 2) / i.item.avek_rabe) * 100)
                WalletTransac.objects.create(user=i.item.author, montant=i.item.avek_rabe)
                Wallet.objects.filter(user=i.item.author).update(montant=i.item.avek_rabe - pourcentage)
            else:
                WalletTransac.objects.create(user=i.item.author, montant=i.item.avek_rabe)
                Wallet.objects.filter(user=i.item.author).update(montant=i.item.avek_rabe)
        else:
            ItemSale.objects.create(author=i.item.author,nom=order.billing_address.nom,prenom=order.billing_address.prenom,id_type=order.billing_address.id_type,id_number=order.billing_address.id_number,client=re_user, code=transaction_id,title=i.item.title,quantiter=i.quantity,etat=i.item.etat,image=i.item.image,price=i.item.prix)
            if i.item.prix > 50 and i.item.prix < 250:
                Wallet.objects.filter(user=i.item.author).update(montant=i.item.prix - 4)
                WalletTransac.objects.create(user=i.item.author, montant=i.item.prix)
            elif i.item.prix > 250:
                pourcentage = 100 - round(((i.item.avek_rabe - 2) / i.item.prix) * 100)
                WalletTransac.objects.create(user=i.item.author, montant=i.item.prix)
                Wallet.objects.filter(user=i.item.author).update(montant=i.item.prix - pourcentage)
            else:
                WalletTransac.objects.create(user=i.item.author, montant=i.item.prix)
                Wallet.objects.filter(user=i.item.author).update(montant=i.item.prix)    
    payment = Payment(
    user=request.user,
    charge_id=body['payID'],
    amount=order.get_total()
    )
    payment.save()

    # assign the payment to the order
    order.ordered = True
    order.payment = payment
    # TODO : assign ref code
    order.ref_code = create_ref_code()
    order.save()
    date_now = datetime.datetime.now()
    livraison = LivraisonStaff.objects.get(zone=order.billing_address.city)
    product = Order.objects.get(user=re_user,ordered=True,ref_code=transaction_id)
    from_email = settings.EMAIL_HOST_USER
    to_email = [livraison.email]
    data = {
        'livraison': livraison,
        'user': re_user,
        'product': product,
        'order': order,
        'date_now':date_now
    }

    html_content = render_to_string('sellers/livrezon.html', data)
    text_content = strip_tags(html_content)

    # create the email, and attach the HTML version as well.
    msg1 = EmailMultiAlternatives("vous avez une livraison a effectuer", text_content, from_email, to_email)
    msg1.attach_alternative(html_content, "text/html")
    msg1.send(fail_silently=False)
    
    #vendeur
    for i in Order.objects.get(user=re_user,ordered=True,ref_code=transaction_id).items.all():
        subjectvend = "hello %s, (ventes!!!)" % i.item.author.username
        send_mail(subjectvend, "Vous venez de vendre quelques produits, veuillez connectez afin de voir le produit vendu \n assurez vous que les produits sont tous disponible pour les livraisons",from_email, [i.item.author.email], fail_silently=False)
    #clients
    html_contentclient = render_to_string('sellers/livrezon.html', data)
    text_contentclient = strip_tags(html_contentclient)

    # create the email, and attach the HTML version as well.
    msg1 = EmailMultiAlternatives("Commande validee", text_contentclient, from_email, [re_user.email])
    msg1.attach_alternative(html_contentclient, "text/html")
    msg1.send(fail_silently=False)
    
    
    html_content_admin = render_to_string('sellers/livrezonadmin.html', data)
    text_content_admin = strip_tags(html_content_admin)

    # create the email, and attach the HTML version as well.
    mail_admins("livraison disponible", text_content_admin, html_message=html_content_admin)
    messages.success(request, "transaction reussi, un mail vous a ete envoyer")
    return render(request, 'payment-paypal-done.html', {'order': order})

@csrf_exempt
def payment_p_canceled(request):
    return render(request, 'payment-paypal-cancelled.html')

def order_view(request):
    """
    Render thank you page with order number,
    after transaction is made.checkout
    """
    # order_id = request.session['order_id']
    order = ItemSale.objects.filter(client=request.user).order_by('-created')
    context = {
        'orders': order,
    }
    return render(request, 'order_view.html', context)

class PaymentView(LoginRequiredMixin, View):
    def get(self, *args, **kwargs):
        # order
        order = Order.objects.get(user=self.request.user, ordered=False)
        if order.billing_address:
            context = {
                'order': order,
                'DISPLAY_COUPON_FORM': False
            }
            return render(self.request, "payment.html", context)
        else:
            messages.warning(
                self.request, "u have not added a billing address")
            return redirect("core:checkout")

    def post(self, *args, **kwargs):
        order = Order.objects.get(user=self.request.user, ordered=False)
        token = self.request.POST.get('stripeToken')
        amount = int(order.get_total() * 100)
        try:
            ordob = Order.objects.get(user=re_user,ordered=False).items.all()
            for i in ordob:
                if i.item.avek_rabe:
                    ItemSale.objects.create(author=i.item.author,nom=order.billing_address.nom,prenom=order.billing_address.prenom,id_type=order.billing_address.id_type,id_number=order.billing_address.id_number,client=re_user, code=transaction_id,title=i.item.title,quantiter=i.quantity,etat=i.item.etat,image=i.item.image,price=i.item.avek_rabe)
                    if i.item.avek_rabe > 50 and i.item.avek_rabe < 250:
                        Wallet.objects.filter(user=i.item.author).update(montant=i.item.avek_rabe - 4)
                        WalletTransac.objects.create(user=i.item.author, montant=i.item.avek_rabe)
                    elif i.item.avek_rabe > 250:
                        pourcentage = 100 - round(((i.item.avek_rabe - 2) / i.item.avek_rabe) * 100)
                        WalletTransac.objects.create(user=i.item.author, montant=i.item.avek_rabe)
                        Wallet.objects.filter(user=i.item.author).update(montant=i.item.avek_rabe - pourcentage)
                    else:
                        WalletTransac.objects.create(user=i.item.author, montant=i.item.avek_rabe)
                        Wallet.objects.filter(user=i.item.author).update(montant=i.item.avek_rabe)
                else:
                    ItemSale.objects.create(author=i.item.author,nom=order.billing_address.nom,prenom=order.billing_address.prenom,id_type=order.billing_address.id_type,id_number=order.billing_address.id_number,client=re_user, code=transaction_id,title=i.item.title,quantiter=i.quantity,etat=i.item.etat,image=i.item.image,price=i.item.prix)
                    if i.item.prix > 50 and i.item.prix < 250:
                        Wallet.objects.filter(user=i.item.author).update(montant=i.item.prix - 4)
                        WalletTransac.objects.create(user=i.item.author, montant=i.item.prix)
                    elif i.item.prix > 250:
                        pourcentage = 100 - round(((i.item.avek_rabe - 2) / i.item.prix) * 100)
                        WalletTransac.objects.create(user=i.item.author, montant=i.item.prix)
                        Wallet.objects.filter(user=i.item.author).update(montant=i.item.prix - pourcentage)
                    else:
                        WalletTransac.objects.create(user=i.item.author, montant=i.item.prix)
                        Wallet.objects.filter(user=i.item.author).update(montant=i.item.prix) 
            charge = stripe.Charge.create(
                amount=amount,  # cents
                currency="USD",
                source=token
            )
            # create the payment
            payment = Payment()
            payment.charge_id = charge['id']
            payment.user = self.request.user
            payment.amount = order.get_total()
            payment.save()

            # assign the payment to the order
            order.ordered = True
            order.payment = payment
            # TODO : assign ref code
            order.ref_code = create_ref_code()
            order.save()
            
            date_now = datetime.datetime.now()
            livraison = LivraisonStaff.objects.get(zone=order.billing_address.city)
            product = Order.objects.get(user=re_user,ordered=True,ref_code=transaction_id)
            from_email = settings.EMAIL_HOST_USER
            to_email = [livraison.email]
            data = {
                'livraison': livraison,
                'user': re_user,
                'product': product,
                'order': order,
                'date_now':date_now
            }
    
            html_content = render_to_string('sellers/livrezon.html', data)
            text_content = strip_tags(html_content)
    
            # create the email, and attach the HTML version as well.
            msg1 = EmailMultiAlternatives("vous avez une livraison a effectuer", text_content, from_email, to_email)
            msg1.attach_alternative(html_content, "text/html")
            msg1.send(fail_silently=False)
            
            #vendeur
            for i in Order.objects.get(user=re_user,ordered=True,ref_code=transaction_id).items.all():
                subjectvend = "hello %s, (ventes!!!)" % i.item.author.username
                send_mail(subjectvend, "Vous venez de vendre quelques produits, veuillez connectez afin de voir le produit vendu \n assurez vous que les produits sont tous disponible pour les livraisons",from_email, [i.item.author.email], fail_silently=False)
            #clients
            html_contentclient = render_to_string('sellers/livrezon.html', data)
            text_contentclient = strip_tags(html_contentclient)
    
            # create the email, and attach the HTML version as well.
            msg1 = EmailMultiAlternatives("Commande validee", text_contentclient, from_email, [re_user.email])
            msg1.attach_alternative(html_contentclient, "text/html")
            msg1.send(fail_silently=False)
            
            
            html_content_admin = render_to_string('sellers/livrezonadmin.html', data)
            text_content_admin = strip_tags(html_content_admin)
    
            # create the email, and attach the HTML version as well.
            mail_admins("livraison disponible", text_content_admin, html_message=html_content_admin)
            messages.success(request, "transaction reussi, un mail vous a ete envoyer")
            # messages.error(self.request, "La livraison n'est pas disponible par rapport a votre addresse")
            return redirect("/")

        except stripe.error.CardError as e:
            # Since it's a decline, stripe.error.CardError will be caught
            body    = json_body
            err     = body.get('error', {})
            messages.error(self.request, f"{err.get('message')}")
            return redirect("/")

        except stripe.error.RateLimitError as e:
            # Too many requests made to the API too quickly
            messages.error(self.request, "Rate limit error")
            return redirect("/")

        except stripe.error.InvalidRequestError as e:
            # Invalid parameters were supplied to Stripe's API
            messages.error(self.request, "Invalid parameter")
            return redirect("/")

        except stripe.error.AuthenticationError as e:
            # Authentication with Stripe's API failed
            # (maybe you changed API keys recently)
            messages.error(self.request, "Not authenticated")
            return redirect("/")

        except stripe.error.APIConnectionError as e:
            # Network communication with Stripe failed
            messages.error(self.request, "Network error")
            return redirect("/")

        except stripe.error.StripeError as e:
            # Display a very generic error to the user, and maybe send
            # yourself an email
            messages.error(self.request, "Something wrong, please try again")
            return redirect("/")

        except Exception as e:
            # Something else happened, completely unrelated to Stripe
            messages.error(self.request, "a serious error, we have been notified")
            return redirect("/")


def home(request):
    boutiks = Boutique.objects.filter(label='O')
    if request.user.is_authenticated:
        boutikpam = Boutique.objects.filter(author=request.user, label='O')
    else:
        boutikpam = Boutique.objects.filter(label='O')
    # produit1_slide = Item.objects.all()[:4]
    # prodres = sorted(chain(produit1_slide,produit2_slide), key=attrgetter('prix'))
    items = Item.objects.all()
    afis = Affiliation.objects.filter(is_active=True)
    paginator = Paginator(items, 20)
    page = request.GET.get('page')
    try:
        items = paginator.page(page)
    except PageNotAnInteger:
        items = paginator.page(1)
    except EmptyPage:
        items = paginator.page(paginator.num_pages)
    context = {
        'items': items,
        'paginate': True
    }
    return render(request, 'index.html', {'items': items, 'boutiks': boutiks, 'afis':afis, 'boutikpam':boutikpam})

class OrderSummaryView(LoginRequiredMixin, View):
    def get(self, *args, **kwargs):
        try:
            order = Order.objects.get(user=self.request.user, ordered=False)
            context = {
                'object': order,
                'couponform': CouponForm(),
                'DISPLAY_COUPON_FORM': True
            }
            return render(self.request, 'order_summary.html', context)
        except ObjectDoesNotExist:
            messages.error(self.request, "dezole, ou pa gen okenn komand aktif sou sistem nan")
            return redirect("/") 


def shop(request):
    items = Item.objects.all()
    paginator = Paginator(items, 50)
    page = request.GET.get('page')
    try:
        items = paginator.page(page)
    except PageNotAnInteger:
        items = paginator.page(1)
    except EmptyPage:
        items = paginator.page(paginator.num_pages)
    context = {
        'items': items,
        'paginate': True
    }
    return render(request, 'shop.html', {'items': items})


# class CategoryView(DetailView):
#     model = Category
#     template_name = "category.html"

class CategoryView(View):
    def get(self, *args, **kwargs):
        category = Category.objects.get(slug=self.kwargs['slug'])
        item = Item.objects.filter(category=category, is_active=True)
        context = {
            'object_list': item,
            'category_title': category,
            'category_description': category.description,
        }
        return render(self.request, "category.html", context)


@login_required
def add_to_cart(request, slug):
    item = get_object_or_404(Item, slug=slug)
    order_item, created = OrderItem.objects.get_or_create(
        item=item,
        user=request.user,
        ordered=False
    )
    order_qs = Order.objects.filter(user=request.user, ordered=False)
    if order_qs.exists():
        order = order_qs[0]
        quan1 = int(order_item.item.quantiter_disponible)
        quan2 = int(order_item.quantity)
        if order.items.filter(item__slug=item.slug).exists():
            while (quan1 > quan2):
                order_item.quantity += 1
                order_item.save()
                messages.info(request, "kantite pwodwi a chanje avek sikse")
                return redirect("core:order-summary")
            else:
                messages.info(request, "ce produit est limiter.")
                return redirect("core:order-summary")
        else:
            order.items.add(order_item)
            messages.info(request, "pwodwi a ajoute nan panyew la avek sikse")
            return redirect("core:order-summary")
    else:
        ordered_date = timezone.now()
        order = Order.objects.create(
            user=request.user, ordered_date=ordered_date)
        order.items.add(order_item)
        messages.info(request, "pwodwi a ajoute nan panyew la avek sikse")
    return redirect("core:order-summary")


@login_required
def remove_from_cart(request, slug):
    item = get_object_or_404(Item, slug=slug)
    order_qs = Order.objects.filter(
        user=request.user,
        ordered=False)
    if order_qs.exists():
        order = order_qs[0]
        # check if the order item is in the order
        if order.items.filter(item__slug=item.slug).exists():
            order_item = OrderItem.objects.filter(
                item=item,
                user=request.user,
                ordered=False
            )[0]
            if order_item.quantity > 1:
                order_item.quantity -= 1
                order_item.save()
            else:
                order.items.remove(order_item)
            messages.info(request, "kantite pwodwi ki nan panyew la chanje")
            return redirect("core:order-summary")
        else:
            # add a message saying the user dosent have an order
            messages.info(request, "pwodwi sila a pa nan panyew la, mesi!!")
            return redirect("core:product", slug=slug)
    else:
        # add a message saying the user dosent have an order
        messages.info(request, "dezole, ou pa gen okenn komand aktif sou sistem nan")
        return redirect("core:product", slug=slug)
    return redirect("core:product", slug=slug)


@login_required
def remove_single_item_from_cart(request, slug):
    item = get_object_or_404(Item, slug=slug)
    order_qs = Order.objects.filter(
        user=request.user,
        ordered=False)
    if order_qs.exists():
        order = order_qs[0]
        # check if the order item is in the order
        if order.items.filter(item__slug=item.slug).exists():
            order_item = OrderItem.objects.filter(
                item=item,
                user=request.user,
                ordered=False
            )[0]
            if order_item.quantity > 1:
                order_item.quantity -= 1
                order_item.save()
            else:
                order.items.remove(order_item)
            messages.info(request, "kantite pwodwi a chanje avek sikse")
            return redirect("core:order-summary")
        else:
            # add a message saying the user dosent have an order
            messages.info(request, "pwodwi sila a pa nan panyew la, mesi!!")
            return redirect("core:product", slug=slug)
    else:
        # add a message saying the user dosent have an order
        messages.info(request, "dezole, ou pa gen okenn komand aktif sou sistem nan")
        return redirect("core:product", slug=slug)
    return redirect("core:product", slug=slug)


def get_coupon(request, code):
    try:
        coupon = Coupon.objects.get(code=code)
        return coupon
    except ObjectDoesNotExist:
        messages.info(request, "dezole, koupon ou antre a pa egziste")
        return redirect("core:checkout")


class AddCouponView(LoginRequiredMixin, View):
    def post(self, *args, **kwargs):
        form = CouponForm(self.request.POST or None)
        if form.is_valid():
            try:
                code = form.cleaned_data.get('code')
                order = Order.objects.get(
                    user=self.request.user, ordered=False)
                order.coupon = get_coupon(self.request, code)
                order.save()
                messages.success(self.request, "Successfully added coupon")
                return redirect("core:checkout")

            except ObjectDoesNotExist:
                messages.info(request, "dezole, ou pa gen okenn komand aktif sou sistem nan")
                return redirect("core:checkout")


class RequestRefundView(View):
    def get(self, *args, **kwargs):
        form = RefundForm()
        context = {
            'form': form
        }
        return render(self.request, "request_refund.html", context)

    def post(self, *args, **kwargs):
        form = RefundForm(self.request.POST)
        if form.is_valid():
            ref_code = form.cleaned_data.get('ref_code')
            message = form.cleaned_data.get('message')
            email = form.cleaned_data.get('email')
            # edit the order
            try:
                order = Order.objects.get(ref_code=ref_code)
                order.refund_requested = True
                order.save()

                # store the refund
                refund = Refund()
                refund.order = order
                refund.reason = message
                refund.email = email
                refund.save()

                messages.info(self.request, "Your request was received")
                return redirect("core:request-refund")

            except ObjectDoesNotExist:
                messages.info(self.request, "This order does not exist")
                return redirect("core:request-refund")
