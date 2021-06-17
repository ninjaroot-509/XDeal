from django.contrib import admin
import threading
from django.core.mail import (send_mail, BadHeaderError, EmailMessage)
from .models import *
from .forms import *


# Register your models here.


def make_refund_accepted(modeladmin, request, queryset):
    queryset.update(refund_requested=False, refund_granted=True)


make_refund_accepted.short_description = 'Mettre à jour les commandes de remboursement accordées'


class OrderAdmin(admin.ModelAdmin):
    list_display = ['user',
                    'ordered',
                    'being_delivered',
                    'received',
                    'refund_requested',
                    'refund_granted',
                    'shipping_address',
                    'billing_address',
                    'payment',
                    'coupon'
                    ]
    list_display_links = [
        'user',
        'shipping_address',
        'billing_address',
        'payment',
        'coupon'
    ]
    list_filter = ['user',
                   'ordered',
                   'being_delivered',
                   'received',
                   'refund_requested',
                   'refund_granted']
    search_fields = [
        'user__username',
        'ref_code'
    ]
    actions = [make_refund_accepted]


class AddressAdmin(admin.ModelAdmin):
    list_display = [
        'user',
        'nom',
        'prenom',
        'id_number',
        'quartier_addresse',
        'apartement_addresse',
        'city',
        'address_type',
        'default'
    ]
    list_filter = ['default', 'address_type']
    search_fields = ['user', 'quartier_addresse','nom','prenom', 'apartement_addresse', 'city']


def copy_items(modeladmin, request, queryset):
    for object in queryset:
        object.id = None
        object.save()


copy_items.short_description = 'Dupliquer produits'


class ItemAdmin(admin.ModelAdmin):
    list_display = [
        'title',
        'category',
    ]
    list_filter = ['title', 'category']
    search_fields = ['title', 'category']
    # prepopulated_fields = {"slug": ("title",)}
    actions = [copy_items]

class CategoryAdmin(admin.ModelAdmin):
    list_display = [
        'title',
        'is_active'
    ]
    list_filter = ['title', 'is_active']
    search_fields = ['title', 'is_active']
    prepopulated_fields = {"slug": ("title",)}


admin.site.register(Item, ItemAdmin)
admin.site.register(Category, CategoryAdmin)

admin.site.register(OrderItem)
# admin.site.register(ItemSeller)
admin.site.register(Order, OrderAdmin)
admin.site.register(Payment)
admin.site.register(Coupon)
admin.site.register(Refund)
admin.site.register(Boutique)
admin.site.register(BillingAddress, AddressAdmin)

class ContactusAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject','date',)
    search_fields = ('name', 'email',)
    date_hierarchy = 'date'

admin.site.register(Contactus, ContactusAdmin)
admin.site.register(Profile)
admin.site.register(Wishlist)
admin.site.register(Wallet)
admin.site.register(LivraisonStaff)
admin.site.register(ItemSale)

class RetraitAdmin(admin.ModelAdmin):
    list_display = ['user',
                    'montant',
                    'envoyer',
                    'date']
    list_display_links = [
        'user',
        'montant',
    ]
    list_filter = ['user',
                   'montant',
                   'envoyer',
                   'date']
    search_fields = [
        'user__username',
    ]
admin.site.register(Retrait, RetraitAdmin)
class DepotAdmin(admin.ModelAdmin):
    list_display = ['user',
                    'montant',
                    'date']
    list_display_links = [
        'user',
        'montant',
    ]
    list_filter = ['user',
                   'montant',
                   'date']
    search_fields = [
        'user__username',
    ]
admin.site.register(WalletTransac, DepotAdmin)
admin.site.register(Affiliation)

class EmailThread(threading.Thread):
    def __init__(self, sujet, html_content, recipient_list):
        self.sujet = sujet
        self.recipient_list = recipient_list
        self.html_content = html_content
        threading.Thread.__init__(self)

    def run(self):
        msg = EmailMessage(self.sujet, self.html_content, settings.EMAIL_HOST_USER, self.recipient_list)
        msg.content_subtype = "html"
        try:
            msg.send()
        except BadHeaderError:
            return HttpResponse('En-tête non valide trouvé.')

class BroadCast_Email_Admin(admin.ModelAdmin):
    form = BroadCast_EmailAdminForm
    # model = BroadCast_Email

    def submit_email(self, request, obj): #`obj` is queryset, so there we only use first selection, exacly obj[0]
        list_email_user = [ p.email for p in User.objects.all() ] #: if p.email != settings.EMAIL_HOST_USER   #this for exception
        obj_selected = obj[0]
        EmailThread(obj_selected.sujet, mark_safe(obj_selected.message), list_email_user).start()
    submit_email.short_description = "Envoyer les mails (n'oublie pas!! 1 sélection uniquement)"
    submit_email.allow_tags = True

    actions = [ 'submit_email' ]

    list_display = ("sujet", "creer")
    search_fields = ['sujet',]

admin.site.register(BroadCast_Email, BroadCast_Email_Admin)