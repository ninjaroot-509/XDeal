from django import forms
from django_countries.fields import CountryField
from django_countries.widgets import CountrySelectWidget
from django.contrib.auth.models import User
from django.conf import settings
from .models import *
from captcha.fields import ReCaptchaField

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = [ 
            'photo_profile',
            'quartier_addresse',
            'apartement_addresse',
            'city',
            'phone',
            'phone_2',
            'moncash',
            'biographie',
            'facebook',
            'whatsapp',
            'instagram',
        ]

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = [
            'username', 
            'first_name', 
            'last_name', 
            'email', 
        ]
        
class ContactusForm(forms.ModelForm):
 
    class Meta:
        model = Contactus
        fields = '__all__'


PAYMENT_CHOICES = (
    ('M', 'Moncash'),
    # ('C', 'Carte-de-débit'),
    ('P', 'PayPal et Carte debit'),
    ('B', 'Portefeuille'),
)


class CheckoutForm(forms.Form):
    quartier_addresse = forms.CharField(required=True, widget=forms.TextInput(attrs={
        'placeholder': '1234 Main St',
        'class': 'form-control',
        'required':'required'
    }))
    apartement_addresse = forms.CharField(required=True, widget=forms.TextInput(attrs={
        'placeholder': 'Apartment or suite',
        'class': 'form-control',
        'required':'required'
    }))
    city = forms.ChoiceField(widget=forms.Select(attrs={
        'required':'required'
    }), choices=settings.CHOICES_CITY)
    id_type = forms.ChoiceField(widget=forms.Select(attrs={
        'required':'required'
    }), choices=CHOICES_TYPE_ID)
    id_number = forms.CharField(required=True, widget=forms.TextInput(attrs={
        'placeholder': 'ID Number',
        'class': 'form-control',
        'required':'required'
    }))
    nom = forms.CharField(required=True, widget=forms.TextInput(attrs={
        'placeholder': 'Nom',
        'class': 'form-control',
        'required':'required'
    }))
    prenom = forms.CharField(required=True, widget=forms.TextInput(attrs={
        'placeholder': 'Prenom',
        'class': 'form-control',
        'required':'required'
    }))
    payment_option = forms.ChoiceField(widget=forms.RadioSelect(attrs={
        'class': 'input-text',
        'required':'required'
    }), choices=PAYMENT_CHOICES)
    # captcha = ReCaptchaField()

class CouponForm(forms.Form):
    code = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'input-text',
        'placeholder': 'Enter promo code'
    }))


class RefundForm(forms.Form):
    ref_code = forms.CharField()
    message = forms.CharField(widget=forms.Textarea(attrs={
        'rows': 4
    }))
    email = forms.EmailField()


class BoutikForm(forms.ModelForm):
    class Meta:
        model = Boutique
        fields = [
            'name',
            'type_boutique', 
            'quartier_addresse',
            'apartement_addresse',
            'city',
            'image', 
            'description'
        ]
    

class ItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = (
            'boutique',
            'title',
            'prix',
            'avek_rabe',
            'label',
            'size',
            'category',
            'quantiter_disponible',
            'etat',
            'description_court',
            'description_long',
            'image',
            'photo_1',
            'photo_2',
            'photo_3',
            'photo_4',
            'is_active'
        )

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)

        # filter by owner user
        self.fields['boutique'].queryset = self.fields['boutique'].queryset.filter(author=user, label='O')
        
from ckeditor.widgets import CKEditorWidget

class BroadCast_EmailAdminForm(forms.ModelForm):
    message = forms.CharField(widget=CKEditorWidget(config_name='default'))
    class Meta:
        model = BroadCast_Email
        fields = '__all__'