from django.contrib import admin
from django import forms
from .models import *
import threading
from ckeditor.widgets import CKEditorWidget
from django.core.mail import (send_mail, BadHeaderError, EmailMessage)
# Register your models here.
class CategoryProdAdmin(admin.ModelAdmin):
    list_display = [
        'title',
        'is_active'
    ]
    list_editable = ['is_active',]
    list_filter = ['title', 'is_active']
    search_fields = ['title', 'is_active']
    prepopulated_fields = {"slug": ("title",)}
admin.site.register(CategoryProd, CategoryProdAdmin)

class CategoryStoreAdmin(admin.ModelAdmin):
    list_display = [
        'title',
        'is_active'
    ]
    list_editable = ['is_active',]
    list_filter = ['title', 'is_active']
    search_fields = ['title', 'is_active']
    prepopulated_fields = {"slug": ("title",)}
admin.site.register(CategoryStore, CategoryStoreAdmin)

class CategoryWorkAdmin(admin.ModelAdmin):
    list_display = [
        'title',
        'is_active'
    ]
    list_editable = ['is_active',]
    list_filter = ['title', 'is_active']
    search_fields = ['title', 'is_active']
    prepopulated_fields = {"slug": ("title",)}
admin.site.register(CategoryWork, CategoryWorkAdmin)
admin.site.register(Profile)

class WalletAdmin(admin.ModelAdmin):
    list_display = [
        'user',
        'montant',
    ]
    search_fields = ['montant', 'user']
admin.site.register(Wallet, WalletAdmin)

class WalletTransactionAdmin(admin.ModelAdmin):
    list_display = [
        'user',
        'montant',
    ]
    list_filter = ['date', 'user']
    search_fields = ['montant', 'user', 'date']
admin.site.register(WalletTransaction, WalletTransactionAdmin)

class RetraitAdmin(admin.ModelAdmin):
    list_display = [
        'user',
        'montant',
        'envoyer',
        'is_done'
    ]
    list_editable = ['is_done',]
    list_filter = ['date', 'user', 'envoyer', 'is_done']
    search_fields = ['montant', 'user', 'date']
admin.site.register(Retrait, RetraitAdmin)

class WalletRequestedAdmin(admin.ModelAdmin):
    list_display = [
        'user',
        'montant',
        'is_complete',
        'date'
    ]
    list_filter = ['date', 'user', 'is_complete']
    search_fields = ['montant', 'user', 'date']
admin.site.register(WalletRequested, WalletRequestedAdmin)

def make_refund_accepted(modeladmin, request, queryset):
    queryset.update(refund_requested=False, refund_granted=True)


make_refund_accepted.short_description = 'Mettre à jour les commandes de remboursement accordées'

# class OrderItemInline(admin.TabularInline):
#     model = OrderItem
#     raw_id_fields = ('item', )
#     readonly_fields = ('prix', )
#     extra = 0


class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'ordered_date', 'user', 'being_delivered', 'received', 'refund_requested')
    list_display_links = ('id', 'ordered_date', )
    list_editable = ('being_delivered', 'received', 'refund_requested',)
    list_filter = ('being_delivered', 'received', 'refund_requested', 'ordered_date', )
    search_fields = [
        'user__username',
        'ref_code'
    ]
    actions = [make_refund_accepted]
    fieldsets = (
        (None, {'fields': ('user', 'being_delivered', 'received', 'refund_requested', )}),
        (
            'Billing Details', {
                'fields': (
                    'billing_addresse',
                    'billing_addresse2',
                    'billing_apartement_addresse',
                    'billing_city',
                )
            }
        ),
        (
            'Shipping Details', {
                'fields': (
                    'shipping_addresse',
                    'shipping_addresse2',
                    'shipping_apartement_addresse',
                    'shipping_city',
                )
            }
        )
    )
    # inlines = [
    #     OrderItemInline,
    # ]


admin.site.register(Order, OrderAdmin)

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
admin.site.register(Item, ItemAdmin)

admin.site.register(OrderItem)
admin.site.register(Coupon)
admin.site.register(Refund)
admin.site.register(Boutique)

class ContactusAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject','date',)
    search_fields = ('name', 'email',)
    date_hierarchy = 'date'

admin.site.register(Contactus, ContactusAdmin)
admin.site.register(Wishlist)
admin.site.register(LivraisonStaff)
admin.site.register(ItemSale)

class BroadCast_EmailAdminForm(forms.ModelForm):
    message = forms.CharField(widget=CKEditorWidget(config_name='default'))
    class Meta:
        model = BroadCast_Email
        fields = '__all__'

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

admin.site.register(BidPro)
admin.site.register(LiveBidPro)
admin.site.register(BidWork)
admin.site.register(LiveBidWork)
admin.site.register(CashBack)