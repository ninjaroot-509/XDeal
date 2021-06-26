from rest_framework import serializers
from deal.models import *
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login

class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = '__all__'
        # read_only_fields = ('user',)

class WalletSerializer(serializers.ModelSerializer):
    class Meta:
        model = Wallet
        fields = '__all__'
        # read_only_fields = ('user',)

class WalletTransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = WalletTransaction
        fields = '__all__'
        # read_only_fields = ('user',)

class RetraitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Retrait
        fields = '__all__'
        # read_only_fields = ('user',)

class CategoryProdSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoryProd
        fields = '__all__'

class CategoryStoreSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoryStore
        fields = '__all__'

class CategoryWorkSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoryWork
        fields = '__all__'

class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = '__all__'

class ItemSerializer(serializers.ModelSerializer):
    etat_display = serializers.CharField(
        source='get_etat_display'
    )
    size_display = serializers.CharField(
        source='get_size_display'
    )
    city_display = serializers.CharField(
        source='boutique.get_city_display'
    )
    addresse = serializers.CharField(
        source='boutique.addresse'
    )
    class Meta:
        model = Item
        fields = '__all__'

class BoutiqueSerializer(serializers.ModelSerializer):
    class Meta:
        model = Boutique
        fields = '__all__'
        
class LiveBidProSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(
        source='user.username'
    )
    class Meta:
        model = LiveBidPro
        fields = '__all__'

class LiveBidWorkSerializer(serializers.ModelSerializer):
    class Meta:
        model = LiveBidWork
        fields = '__all__'

class BidWorkSerializer(serializers.ModelSerializer):
    bid_work = LiveBidProSerializer(read_only=True, many=True)
    city_display = serializers.CharField(
        source='get_city_display'
    )
    cate_name = serializers.CharField(
        source='category.title'
    )
    # get_image = serializers.ImageField(source='image')
    class Meta:
        model = BidWork
        fields = '__all__'

class BidProSerializer(serializers.ModelSerializer):
    bid_prod = LiveBidProSerializer(read_only=True, many=True)
    etat_display = serializers.CharField(
        source='get_etat_display'
    )
    size_display = serializers.CharField(
        source='get_size_display'
    )
    city_display = serializers.CharField(
        source='get_city_display'
    )
    # get_image = serializers.ImageField(source='image')
    class Meta:
        model = BidPro
        fields = '__all__'


class UserSerializer(serializers.ModelSerializer):
    class Meta: 
        model = User
        fields = '__all__'


class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'password')
        extra_kwargs = {'password': {'write_only':True}}
        # read_only_fields = ('id',)

    def create(self, validated_data):
        user = User.objects.create_user(validated_data['username'], validated_data['email'], validated_data['password'])
        return user

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()
    # read_only_fields = ('id',)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Identifiants incorrects")

class WalletRequestedSerializer(serializers.ModelSerializer):
    class Meta:
        model = WalletRequested 
        fields = '__all__'

    