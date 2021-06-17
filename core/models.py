from django.conf import settings
from django.db import models
from django.db.models import Sum
from django.shortcuts import reverse
from django_countries.fields import CountryField
from autoslug import AutoSlugField

from django.db.models.signals import post_save
from django.dispatch import receiver
from phonenumber_field.modelfields import PhoneNumberField
from stdimage import StdImageField, JPEGField

from ckeditor.fields import RichTextField
# Create your models here. 
        
class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    biographie = models.TextField(max_length=500, blank=True)
    phone = PhoneNumberField(help_text="ici c'est votre numero personnel")
    phone_2 = PhoneNumberField(help_text="si vous avez plusieur au cas ou!", null=True, blank=True)
    moncash = PhoneNumberField(help_text="votre numero de moncash", null=True, blank=True)
    quartier_addresse = models.CharField(max_length=100)
    apartement_addresse = models.CharField(max_length=100)
    # departement = models.CharField(max_length=100)
    city = models.CharField(choices=settings.CHOICES_CITY, max_length=4)
    facebook = models.CharField(max_length=200, help_text="example: https://facebook.web/{username}/", null=True, blank=True)
    whatsapp = models.CharField(max_length=200, help_text="example: +50943208550", null=True, blank=True)
    instagram = models.CharField(max_length=200, help_text="example: https://instagram.com/{username}/", null=True, blank=True)
    photo_profile = StdImageField(default='photo.jpg', upload_to='profile_pics/', null=True, blank=True,help_text="entrer votre photo de profile.", variations={'thumbnail': {"width": 300, "height": 300, "crop": True}})
    
    def __str__(self):
        return self.user.username

from django.core.mail import send_mail, BadHeaderError, mail_admins
@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()


def email_new_user(sender, **kwargs):
    if kwargs["created"]:  # only for new users
        new_user = kwargs["instance"] 
        print(new_user.email)
        subject = "New user (%s)" % str(sender.username)
        message = "l'utisateur %s vient juste de creer un compte." % sender.username
        message_to_user = "Bienvenue et merci d'avoir faire confiance a notre site"
        email_user = "%s" % str(new_user.email)
        mail_admins(subject, message)
        # send_mail(subject, message_to_user, 'stanleycastin@gmail.com', email_user, fail_silently=False)
post_save.connect(email_new_user, sender=settings.AUTH_USER_MODEL)


# confirm_title = 'New user %s' % sender.username
# send_mail(confirm_title, "se compte vient juste d'etre creer.", 'stanleycatin19@gmail.com',['stanleycatin19@gmail.com'], fail_silently=False)
    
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
    

LABEL_CHOICES = (
    ('S', 'vente'),
    ('N', 'Nouveau'),
    ('P', 'promotion')
)

ADDRESS_CHOICES = (
    ('B', 'Billing'),
    ('S', 'Shipping'),
)


#     def __str__(self):
#         return "{} - {}".format(self.caption1, self.caption2)

class Category(models.Model):
    title = models.CharField(max_length=100)
    slug = models.SlugField()
    description = models.TextField()
    image = models.FileField(upload_to='categories/img/', blank=True, null=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("core:category", kwargs={
            'slug': self.slug
        })

LABEL_CHOICES_BOUTIQUE = (
    ('O', 'ouvert'),
    ('F', 'fermer')
)

TYPE_CHOICES_BOUTIQUE = (
    ('MG', 'Magasin'),
    ('MK', 'Market'),
    ('SP', 'Shop'),
    ('AG', 'Agence'),
    ('PA', 'Produit Alimentaire'),
    ('PC', 'Produit Cosmetique'),
    ('MS', 'Multi-Service'),
    ('RR', 'Restaurant'),
    ('GG', 'Garage'),
    ('MM', 'Multi-Media'),
    ('QC', 'Quincallerie'),
    ('HT', 'Hotel'),
    ('VH', 'Vehicule'),
    ('AT', 'Auto-Parts'),
    ('PH', 'Pharmacie'),
    ('DP', 'Depot'),
    ('EP', 'Epicerie'),
    ('TM', 'Ti machann'),
    ('MC', 'Materiaux de construction'),
    ('LB', 'Librairie'),
)

class Boutique(models.Model):
    name = models.CharField(max_length=250)
    # localite = models.ForeignKey(Local, on_delete=models.CASCADE)
    label = models.CharField(choices=LABEL_CHOICES_BOUTIQUE, max_length=1, default='F')
    type_boutique = models.CharField(choices=TYPE_CHOICES_BOUTIQUE, max_length=2)
    image = StdImageField(upload_to='boutik/img/', variations={'thumbnail': {"width": 300, "height": 300, "crop": True}})
    slug = AutoSlugField(populate_from='name', unique_with=['name'], unique=True)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, 
                               related_name='boutik_auth', on_delete=models.CASCADE)
    quartier_addresse = models.CharField(max_length=100)
    apartement_addresse = models.CharField(max_length=100)
    # departement = models.CharField(max_length=100)
    city = models.CharField(choices=settings.CHOICES_CITY, max_length=4)
    description = models.TextField()
    created_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ('-created_on',)
    
    def __str__(self):
        return self.name
    
    def type(self):
        return self.get_type_boutique_display()

    def get_absolute_url(self):
        return reverse('core:boutik_detail',args=[self.created_on.year,self.created_on.strftime('%m'),self.created_on.strftime('%d'),self.slug])

# def new_wallet(sender, **kwargs):
#     if kwargs["created"]:  # only for new products
#         new_wallet = kwargs["instance"] 
# post_save.connect(new_wallet, sender=Wallet)
        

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
    ('A', 'An bon etat'),
)


class LivraisonStaff(models.Model):
    email = models.EmailField()
    phone = PhoneNumberField()
    zone = models.CharField(choices=settings.CHOICES_CITY, max_length=4)
    
    def __str__(self):
        return self.zone + "-" + self.email # TODO


class Item(models.Model):
    author = models.ForeignKey(settings.AUTH_USER_MODEL, 
                               related_name='item_author', on_delete=models.CASCADE)
    boutique = models.ForeignKey(Boutique, related_name='items', on_delete=models.CASCADE, help_text="Veuillez etre sure que vous avez deja creer une boutique avant d'en ajouter")
    title = models.CharField(max_length=100)
    prix = models.FloatField()
    avek_rabe = models.FloatField(blank=True, null=True)
    # size = models.CharField(max_length=100, blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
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
    image = StdImageField(upload_to='product_photos/%Y/%m/%d/', variations={'thumbnail': {"width": 300, "height": 300, "crop": True}})
    photo_1 = models.ImageField(upload_to='product_photos/%Y/%m/%d/')
    photo_2 = models.ImageField(
        upload_to='product_photos/%Y/%m/%d/', blank=True, null=True)
    photo_3 = models.ImageField(
        upload_to='product_photos/%Y/%m/%d/', blank=True, null=True)
    photo_4 = models.ImageField(
        upload_to='product_photos/%Y/%m/%d/', blank=True, null=True)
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
        return reverse("core:product", kwargs={
            'slug': self.slug
        })

    def get_add_to_cart_url(self):
        return reverse("core:add-to-cart", kwargs={
            'slug': self.slug
        })

    def get_remove_from_cart_url(self):
        return reverse("core:remove-from-cart", kwargs={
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


class Order(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL,
                             on_delete=models.CASCADE)
    ref_code = models.CharField(max_length=20)
    items = models.ManyToManyField(OrderItem)
    start_date = models.DateTimeField(auto_now_add=True)
    ordered_date = models.DateTimeField()
    ordered = models.BooleanField(default=False)
    shipping_address = models.ForeignKey(
        'BillingAddress', related_name='shipping_address', on_delete=models.SET_NULL, blank=True, null=True)
    billing_address = models.ForeignKey(
        'BillingAddress', related_name='billing_address', on_delete=models.SET_NULL, blank=True, null=True)
    payment = models.ForeignKey(
        'Payment', on_delete=models.SET_NULL, blank=True, null=True)
    coupon = models.ForeignKey(
        'Coupon', on_delete=models.SET_NULL, blank=True, null=True)
    # livraison = models.ForeignKey(LivraisonStaff, on_delete=models.CASCADE)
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

CHOICES_TYPE_ID = (
    ('C', 'CIN'),
    ('P', 'Passport'),
    ('N', 'NIF'),
)

class BillingAddress(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL,
                             on_delete=models.CASCADE)
    quartier_addresse = models.CharField(max_length=100)
    apartement_addresse = models.CharField(max_length=100)
    city = models.CharField(choices=settings.CHOICES_CITY, max_length=4)
    address_type = models.CharField(max_length=1, choices=ADDRESS_CHOICES)
    id_type = models.CharField(choices=CHOICES_TYPE_ID, max_length=1)
    id_number = models.CharField(max_length=250)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    default = models.BooleanField(default=False)

    def __str__(self):
        return self.user.username

    class Meta:
        verbose_name_plural = 'BillingAddresses'


class Payment(models.Model):
    charge_id = models.CharField(max_length=50)
    user = models.ForeignKey(settings.AUTH_USER_MODEL,
                             on_delete=models.SET_NULL, blank=True, null=True)
    amount = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username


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

class Wallet(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    montant = models.FloatField(blank=True, null=True, default=0)
    date = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return '{} a {} Gourdes'.format(self.user.username, self.montant) # TODO

@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_user_wallet(sender, instance, created, **kwargs):
    if created:
        Wallet.objects.create(user=instance)

@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def save_user_wallet(sender, instance, **kwargs):
    instance.wallet.save()
        
class WalletTransac(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    montant = models.FloatField(blank=True, null=True, default=0)
    date = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return '{} a ajoute {} Gourdes, {}'.format(self.user.username, self.montant, self.date) # TODO
    
class Retrait(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    montant = models.FloatField(blank=True, null=True, default=0)
    envoyer = models.BooleanField(default=False)
    date = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return '{} a retire {} Gourdes a portefeuille le {}'.format(self.user.username, self.montant, self.date) # TODO
    
         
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

CHOICES_TYPE_ID_R = (
    ('C', 'CIN'),
    ('P', 'Passport'),
    ('N', 'NIF'),
)

class ItemSale(models.Model):
    author = models.ForeignKey(settings.AUTH_USER_MODEL,related_name='request_author', on_delete=models.CASCADE)
    client = models.ForeignKey(settings.AUTH_USER_MODEL,related_name='request_client', on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    price = models.FloatField()
    quantiter = models.CharField(max_length=100, blank=True, null=True)
    etat = models.CharField(choices=ETATS_CHOICES, max_length=1)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    id_type = models.CharField(choices=CHOICES_TYPE_ID_R, max_length=1)
    id_number = models.CharField(max_length=250)
    code = models.CharField(max_length=50)
    created = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to='product_photos/%Y/%m/%d/')
    status = models.CharField(choices=STATUS_CHOICES, max_length=1, default=STATUS_CHOICES[1][1])
    
    def __str__(self):
        return self.author.username # TODO
        
class Affiliation(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='affiliation/img/')
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return self.name