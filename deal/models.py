from django.db import models
from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver
from phonenumber_field.modelfields import PhoneNumberField
from django.core.mail import send_mail, BadHeaderError, mail_admins
from autoslug import AutoSlugField
from ckeditor.fields import RichTextField
import random 
import string

def create_ref_code():
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=6))


class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    addresse = models.CharField(max_length=200, verbose_name='Adresse')
    addresse2 = models.CharField(max_length=200, verbose_name='Adresse 2', blank=True)
    apartement_addresse = models.CharField(max_length=200, verbose_name="l'apartement")
    city = models.CharField(choices=settings.CHOICES_CITY, max_length=4, verbose_name='ville')
    bio = models.TextField(max_length=500, blank=True)
    phone = PhoneNumberField()
    photo = models.ImageField(default='photo.jpg', upload_to='profile_pics/', null=True, blank=True)
    
    class Meta:
        verbose_name = 'Profile Liste'
        verbose_name_plural = 'Listes des profiles'

    def __str__(self):
        return self.user.username

@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()


# def email_new_user(sender, **kwargs):
#     if kwargs["created"]:  # only for new users
#         new_user = kwargs["instance"] 
#         print(new_user.email)
#         subject = "New user (%s)" % sender.username
#         message = "l'utisateur %s vient juste de creer un compte." % sender.username
#         message_to_user = "Bienvenue et merci d'avoir faire confiance a notre site"
#         email_user = "%s" % new_user.email
#         mail_admins(subject, message)
#         # send_mail(subject, message_to_user, 'stanleycastin@gmail.com', email_user, fail_silently=False)
# post_save.connect(email_new_user, sender=settings.AUTH_USER_MODEL)

class CategoryProd(models.Model):
    title = models.CharField(max_length=100)
    slug = models.SlugField()
    description = models.TextField()
    image = models.FileField(upload_to='categories/img/', blank=True, null=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Categorie'
        verbose_name_plural = 'Listes des categories'

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("category", kwargs={
            'slug': self.slug
        })

class CategoryStore(models.Model):
    title = models.CharField(max_length=100)
    slug = models.SlugField()
    description = models.TextField()
    image = models.FileField(upload_to='categories/img/', blank=True, null=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("category", kwargs={
            'slug': self.slug
        })

class CategoryWork(models.Model):
    title = models.CharField(max_length=100)
    slug = models.SlugField()
    description = models.TextField()
    image = models.FileField(upload_to='categories/img/', blank=True, null=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("category", kwargs={
            'slug': self.slug
        })

class Contactus(models.Model):
    name = models.CharField(max_length=200, help_text="votre nom")
    email = models.EmailField(max_length=200)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    date = models.DateTimeField(auto_now_add=True)
 
    class Meta:
        verbose_name_plural = "Contactus"
 
    def __str__(self):
        return self.name + "-" +  self.email

SIZE_CHOICES_BID_PROD = (
    ('M', 'Medium'),
    ('L', 'Large'),
    ('SL', 'Longueur standard'),
    ('XL', 'Extra Large'),
    ('XXL', 'Double Extra Large'),
    ('SAK', 'Sak'),
    ('P', 'Plat'),
    ('KE', 'Caisse'),
    ('B', 'Boite'),
    ('C', 'Chaise'),
    ('U', 'Unite'),
)

ETATS_CHOICES_BID_PROD = (
    ('N', 'Neuf'),
    ('U', 'Usage'),
    ('F', 'Frais'),
    ('C', 'Chaud'),
    ('A', 'En bonne etat'),
)


class BidPro(models.Model):
    author = models.ForeignKey(settings.AUTH_USER_MODEL, 
                               related_name='bid_prod_auth', on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    prix_estimation = models.FloatField()
    category = models.ForeignKey(CategoryProd, related_name='cate_prod_bid', on_delete=models.CASCADE)
    etat = models.CharField(choices=ETATS_CHOICES_BID_PROD, max_length=1)
    size = models.CharField(choices=SIZE_CHOICES_BID_PROD, max_length=3)
    slug = AutoSlugField(populate_from='title', unique_with=['title'], unique=True)
    description_court = models.CharField(max_length=50)
    description_long = models.TextField()
    addresse = models.CharField(max_length=200, verbose_name='Adresse')
    addresse2 = models.CharField(max_length=200, verbose_name='Adresse 2', blank=True)
    apartement_addresse = models.CharField(max_length=200, verbose_name="l'apartement")
    city = models.CharField(choices=settings.CHOICES_CITY, max_length=4, verbose_name='ville')
    image = models.ImageField(upload_to='product_photos/%Y/%m/%d/')
    photo_1 = models.ImageField(upload_to='product_photos/%Y/%m/%d/')
    photo_2 = models.ImageField(
        upload_to='product_photos/%Y/%m/%d/', blank=True, null=True)
    photo_3 = models.ImageField(
        upload_to='product_photos/%Y/%m/%d/', blank=True, null=True)
    photo_4 = models.ImageField(
        upload_to='product_photos/%Y/%m/%d/', blank=True, null=True)
    ref_code = models.CharField(max_length=50, default=create_ref_code())
    end_at = models.DateTimeField()
    is_active = models.BooleanField(default=True)
    created_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ('-created_on',)
    
    def __str__(self):
        return self.title

class LiveBidPro(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, 
                               related_name='bid_author', on_delete=models.CASCADE)
    bid = models.ForeignKey(BidPro, related_name='bid_prod', on_delete=models.CASCADE)
    prix = models.FloatField()
    created_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)
    is_win = models.BooleanField(default=False)

    class Meta:
        ordering = ('-created_on',)
    
    def __str__(self):
        return self.bid.title

class BidWork(models.Model):
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    category = models.ForeignKey(CategoryWork, on_delete=models.CASCADE)
    slug = AutoSlugField(populate_from='title', unique_with=['title'], unique=True)
    description_court = models.CharField(max_length=50)
    description_long = models.TextField()
    addresse = models.CharField(max_length=200, verbose_name='Adresse')
    addresse2 = models.CharField(max_length=200, verbose_name='Adresse 2', blank=True)
    apartement_addresse = models.CharField(max_length=200, verbose_name="l'apartement")
    city = models.CharField(choices=settings.CHOICES_CITY, max_length=4, verbose_name='ville')
    image = models.ImageField(upload_to='product_photos/%Y/%m/%d/')
    photo_1 = models.ImageField(upload_to='product_photos/%Y/%m/%d/')
    photo_2 = models.ImageField(
        upload_to='product_photos/%Y/%m/%d/', blank=True, null=True)
    photo_3 = models.ImageField(
        upload_to='product_photos/%Y/%m/%d/', blank=True, null=True)
    photo_4 = models.ImageField(
        upload_to='product_photos/%Y/%m/%d/', blank=True, null=True)
    ref_code = models.CharField(max_length=50, default=create_ref_code())
    end_at = models.DateTimeField()
    is_work = models.BooleanField(default=True)
    is_active = models.BooleanField(default=True)
    created_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ('-created_on',)
    
    def __str__(self):
        return self.title

class LiveBidWork(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    bid = models.ForeignKey(BidWork, related_name='bid_work', on_delete=models.CASCADE)
    prix = models.FloatField()
    created_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)
    is_win = models.BooleanField(default=False)

    class Meta:
        ordering = ('-created_on',)
    
    def __str__(self):
        return self.bid.title

LABEL_CHOICES = (
    ('S', 'vente'),
    ('N', 'Nouveau'),
    ('P', 'promotion')
)


#     def __str__(self):
#         return "{} - {}".format(self.caption1, self.caption2)


LABEL_CHOICES_BOUTIQUE = (
    ('O', 'ouvert'),
    ('F', 'fermer')
)

class Boutique(models.Model):
    name = models.CharField(max_length=250)
    label = models.CharField(choices=LABEL_CHOICES_BOUTIQUE, max_length=1, default='O')
    category = models.ForeignKey(CategoryStore, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='boutik/img/', null=True, blank=True)
    slug = AutoSlugField(populate_from='name', unique_with=['name'], unique=True)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, 
                               related_name='boutik_auth', on_delete=models.CASCADE)
    addresse = models.CharField(max_length=200, verbose_name='Adresse')
    addresse2 = models.CharField(max_length=200, verbose_name='Adresse 2', blank=True)
    apartement_addresse = models.CharField(max_length=200, verbose_name="l'apartement")
    city = models.CharField(choices=settings.CHOICES_CITY, max_length=4, verbose_name='ville')
    description = models.TextField()
    created_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ('-created_on',)
    
    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('boutik_detail',args=[self.created_on.year,self.created_on.strftime('%m'),self.created_on.strftime('%d'),self.slug])

# def new_wallet(sender, **kwargs):
#     if kwargs["created"]:  # only for new products
#         new_wallet = kwargs["instance"] 
# post_save.connect(new_wallet, sender=Wallet)
        

class LivraisonStaff(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    zone = models.CharField(choices=settings.CHOICES_CITY, max_length=4)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return self.zone + "-" + self.email # TODO
        
LABEL_CHOICES = (
    ('V', 'vente'),
    ('N', 'nouveau'),
    ('P', 'promotion')
)

LIVRAISON_CHOICES = (
    ('I', 'Inclus'),
    ('P', 'Pas-Inclus')
)

SIZE_CHOICES = (
    ('M', 'Medium'),
    ('L', 'Large'),
    ('SL', 'Longueur standard'),
    ('XL', 'Extra Large'),
    ('XXL', 'Double Extra Large'),
    ('SAK', 'Sak'),
    ('P', 'Plat'),
    ('KE', 'Caisse'),
    ('B', 'Boite'),
    ('C', 'Chaise'),
    ('U', 'Unite'),
)

ETATS_CHOICES = (
    ('N', 'Neuf'),
    ('U', 'Usage'),
    ('F', 'Frais'),
    ('C', 'Chaud'),
    ('A', 'En bonne etat'),
)

class Item(models.Model):
    author = models.ForeignKey(settings.AUTH_USER_MODEL, 
                               related_name='item_author', on_delete=models.CASCADE)
    boutique = models.ForeignKey(Boutique, related_name='items', on_delete=models.CASCADE, help_text="Veuillez etre sure que vous avez deja creer une boutique avant d'en ajouter")
    title = models.CharField(max_length=100)
    prix = models.FloatField()
    prix_reduction = models.FloatField(blank=True, null=True)
    # size = models.CharField(max_length=100, blank=True, null=True)
    category = models.ForeignKey(CategoryProd, related_name='cate_prod', on_delete=models.CASCADE)
    etat = models.CharField(choices=ETATS_CHOICES, max_length=1)
    label = models.CharField(choices=LABEL_CHOICES, max_length=1)
    # livraison = models.CharField(choices=LIVRAISON_CHOICES, max_length=1)
    size = models.CharField(choices=SIZE_CHOICES, max_length=3)
    slug = AutoSlugField(populate_from='title', unique_with=['title'], unique=True)
    quantiter_disponible = models.CharField(max_length=3)
    description_court = models.CharField(max_length=50)
    description_long = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    image = models.ImageField(upload_to='product_photos/%Y/%m/%d/')
    photo_1 = models.ImageField(upload_to='product_photos/%Y/%m/%d/')
    photo_2 = models.ImageField(
        upload_to='product_photos/%Y/%m/%d/', blank=True, null=True)
    photo_3 = models.ImageField(
        upload_to='product_photos/%Y/%m/%d/', blank=True, null=True)
    photo_4 = models.ImageField(
        upload_to='product_photos/%Y/%m/%d/', blank=True, null=True)
    ref_code = models.CharField(max_length=50, default=create_ref_code())
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ('-updated',)

    def __str__(self):
        return self.author.username + "-" + self.title
    
    def get_item_price(self):
        return self.prix

    def get_discount_item_price(self):
        return self.avek_rabe

    def get_amount_saved(self):
        return self.get_item_price() - self.get_discount_item_price()

    def get_absolute_url(self):
        return reverse("product", kwargs={
            'slug': self.slug
        })

    def get_add_to_cart_url(self):
        return reverse("add-to-cart", kwargs={
            'slug': self.slug
        })

    def get_remove_from_cart_url(self):
        return reverse("remove-from-cart", kwargs={
            'slug': self.slug
        })


class OrderItem(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL,
                             on_delete=models.CASCADE)
    ordered = models.BooleanField(default=False)
    item = models.ForeignKey(Item, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.quantity} of {self.item.title}"

    def get_total_item_price(self):
        return self.quantity * self.item.prix

    def get_total_discount_item_price(self):
        return self.quantity * self.item.avek_rabe

    def get_amount_saved(self):
        return self.get_total_item_price() - self.get_total_discount_item_price()

    def get_final_price(self):
        if self.item.avek_rabe:
            return self.get_total_discount_item_price()
        return self.get_total_item_price()

CHOICES_TYPE_ID = (
    ('C', 'CIN'),
    ('P', 'Passport'),
    ('N', 'NIF'),
)

class Order(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL,
                             on_delete=models.CASCADE)
    items = models.ManyToManyField(OrderItem)
    # billing address - autopopulate from user model
    billing_addresse = models.CharField(max_length=200, verbose_name='Adresse')
    billing_addresse2 = models.CharField(max_length=200, verbose_name='Adresse 2', blank=True)
    billing_apartement_addresse = models.CharField(max_length=200, verbose_name="l'apartement")
    billing_city = models.CharField(choices=settings.CHOICES_CITY, max_length=4, verbose_name='ville')
    # shipping address
    shipping_addresse = models.CharField(max_length=200, verbose_name='Adresse')
    shipping_addresse2 = models.CharField(max_length=200, verbose_name='Adresse 2', blank=True)
    shipping_apartement_addresse = models.CharField(max_length=200, verbose_name="l'apartement")
    shipping_city = models.CharField(choices=settings.CHOICES_CITY, max_length=4, verbose_name='ville')
    #end
    ref_code = models.CharField(max_length=20)
    id_type = models.CharField(choices=CHOICES_TYPE_ID, max_length=1)
    id_number = models.CharField(max_length=250)
    start_date = models.DateTimeField(auto_now_add=True)
    ordered_date = models.DateTimeField()
    ordered = models.BooleanField(default=False)
    coupon = models.ForeignKey(
        'Coupon', on_delete=models.SET_NULL, blank=True, null=True)
    being_delivered = models.BooleanField(default=False)
    received = models.BooleanField(default=False)
    refund_requested = models.BooleanField(default=False)
    refund_granted = models.BooleanField(default=False)

    '''
    1. Item added to cart
    2. Adding a BillingAddress
    (Failed Checkout)
    3. Payment
    4. Being delivered
    5. Received
    6. Refunds
    '''

    def __str__(self):
        return self.user.username

    def get_total(self):
        total = 0
        for order_item in self.items.all():
            total += order_item.get_final_price()
        if self.coupon:
            total -= self.coupon.amount
        return total

class Coupon(models.Model):
    code = models.CharField(max_length=15)
    amount = models.FloatField()

    def __str__(self):
        return self.code


class Refund(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    reason = models.TextField()
    accepted = models.BooleanField(default=False)
    email = models.EmailField()

    def __str__(self):
        return f"{self.pk}"


class Wishlist(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)# here CASCADE is the behavior to adopt when the referenced object(because it is a foreign key) is deleted. it is not specific to django,this is an sql standard.
    wished_item = models.ForeignKey(Item,on_delete=models.CASCADE)
    slug = models.CharField(max_length=30,null=True,blank=True)
    added_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.wished_item.title


class BroadCast_Email(models.Model):
    sujet = models.CharField(max_length=200)
    creer = models.DateTimeField(auto_now_add=True)
    update = models.DateTimeField(auto_now=True)
    message = RichTextField()

    def __str__(self):
        return self.sujet

    class Meta:
        verbose_name = "Diffuser un e-mail à tous les membres"
        verbose_name_plural = "Courriel BroadCast"

STATUS_CHOICES = (
    ('A', 'En Attente..'),
    ('L', 'Livrer'),
    ('E', 'En Cours..')
)

CHOICES_TYPE_IDEN_R = (
    ('C', 'CIN'),
    ('P', 'Passport'),
    ('N', 'NIF'),
)

class ItemSale(models.Model):
    author = models.ForeignKey(settings.AUTH_USER_MODEL,related_name='request_author', on_delete=models.CASCADE)
    client = models.ForeignKey(settings.AUTH_USER_MODEL,related_name='request_client', on_delete=models.CASCADE)
    produit = models.ForeignKey(Item,related_name='produits', on_delete=models.CASCADE)
    quantiter = models.CharField(max_length=100, blank=True, null=True)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    iden_type = models.CharField(choices=CHOICES_TYPE_IDEN_R, max_length=1)
    id_number = models.CharField(max_length=250)
    code = models.CharField(max_length=50)
    created = models.DateTimeField(auto_now_add=True)
    status = models.CharField(choices=STATUS_CHOICES, max_length=1, default=STATUS_CHOICES[1][1])
    
    def __str__(self):
        return self.author.username # TODO
        
# class Affiliation(models.Model):
#     name = models.CharField(max_length=100)
#     image = models.ImageField(upload_to='affiliation/img/')
#     is_active = models.BooleanField(default=True)
    
#     def __str__(self):
#         return self.name

class Wallet(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    montant = models.FloatField(default=0)

    class Meta:
        verbose_name = 'Portefeuille Liste'
        verbose_name_plural = 'Listes des portefeuilles'

    def __str__(self):
        return '{} a {} Gourdes'.format(self.user.username, self.montant) # TODO

@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_user_wallet(sender, instance, created, **kwargs):
    if created:
        Wallet.objects.create(user=instance)

@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def save_user_wallet(sender, instance, **kwargs):
    instance.wallet.save()

class CashBack(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    montant = models.FloatField(default=0
    )

    class Meta:
        verbose_name = 'CashBack Liste'
        verbose_name_plural = 'Listes des CashBack'

    def __str__(self):
        return '{} a {} Gourdes'.format(self.user.username, self.montant) # TODO

@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_user_cashback(sender, instance, created, **kwargs):
    if created:
        CashBack.objects.create(user=instance)

@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def save_user_cashback(sender, instance, **kwargs):
    instance.cashback.save()

class WalletRequested(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    montant = models.FloatField(default=0)
    ref_code = models.CharField(max_length=6)
    is_complete = models.BooleanField(default=False)
    date = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Recharge Liste'
        verbose_name_plural = 'Listes des recharges'

    def __str__(self):
        return self.user.username # TODO

class WalletTransaction(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    montant = models.FloatField(default=0)
    date = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Transaction Liste'
        verbose_name_plural = 'Listes des transactions'

    def __str__(self):
        return '{} a recu {} Gourdes le {}'.format(self.user.username, self.montant, self.date) # TODO

    
class Retrait(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    montant = models.FloatField(default=0)
    is_done = models.BooleanField(default=True)
    envoyer = models.BooleanField(default=False)
    date = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Retrait Liste'
        verbose_name_plural = 'Listes des retraits'
    
    def __str__(self):
        return '{} a retire {} Gourdes a son portefeuille le {}'.format(self.user.username, self.montant, self.date) # TODO
        