from datetime import timedelta
from queue import Full
from django.db import models
# from django.contrib.auth.hashers import make_password,check_password
# from django.contrib.auth.models import AbstractUser
# Create your models here.

from django.contrib.auth.models import AbstractBaseUser,PermissionsMixin ,BaseUserManager
# from django.forms import ValidationError


from django.utils import timezone


from django.db.models.signals import post_save
from django.dispatch import receiver
from rest_framework_simplejwt.tokens import RefreshToken

from intergrate import settings



class Livre(models.Model):
 
    class Genre(models.TextChoices):
        Man= 'Man', 'Man'
        Women = 'Women', 'Women'

    titre=models.CharField(max_length=100)
    auteur=models.CharField(max_length=100)
    genre=models.CharField(choices=Genre.choices , max_length=6)
    annee_de_publication=models.DateTimeField()
    nombre_dexemplaires_disponibles=models.IntegerField()






class Emprunts(models.Model):
    id_livreEmprunter=models.ForeignKey('livre' ,on_delete=models.CASCADE ,related_name='livre' )
    id_User=models.ForeignKey('user' ,blank=True ,null=True,  on_delete=models.CASCADE,related_name='user' )
    data_Emprunter=models.DateField(default=timezone.now)
    date_Retour_Pro = models.DateField(null=True, blank=True)
    date_Retour = models.DateField(null=True, blank=True)


    def retourl_livre(self):
        self.date_Retour=timezone.now().date()
        self.save()
    def set_date_Retour_Pro(self):
        self.date_Retour_Pro = timezone.now() + timedelta(minutes=3)
        self.save()

    




class UserManager(BaseUserManager):
    use_in_migrations = True

    def _create_user(self, email, password, **extra_fields):
       
       
       
        
       
        if not email:
            raise ValueError("The given email must be set")
        # Assign the email to the username field as well since the username is email
        email = self.normalize_email(email)

        user = self.model( email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_user(self, email=None, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", False)
        extra_fields.setdefault("is_superuser", False)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)  # Utilisez set_password pour le hachage
        user.save(using=self._db)
        return user
        # return self._create_user( email, password, **extra_fields)

    def create_superuser(self,  email=None, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)

        return self._create_user( email, password, **extra_fields)

class User(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(unique=True)
    names=models.CharField(max_length=30, blank=False)
    password=models.CharField(max_length=128, null=False)
    is_active=models.BooleanField(default=True)
    is_superuser=models.BooleanField(default=False)
    is_staff=models.BooleanField(default=False)
    data_joined=models.DateTimeField(default=timezone.now)
    last_login=models.DateTimeField(null=True , blank=True)
   

    objects = UserManager()
    USERNAME_FIELD = 'email'
    EMAIL_FIELD='email'
    REQUIRED_FIELDS=[]


    def __str__(self):
        return self.email



# class UserManager(BaseUserManager):
#     use_in_migrations = True

#     def _create_user(self, username, email, password, **extra_fields):
#         """
#         Create and save a user with the given username, email, and password.
#         """
#         if not username:
#             raise ValueError("The given username must be set")
#         email = self.normalize_email(email)
#         # Lookup the real model class from the global app registry so this
#         # manager method can be used in migrations. This is fine because
#         # managers are by definition working on the real model.
#         # GlobalUserModel = apps.get_model(
#         #     self.model._meta.app_label, self.model._meta.object_name
#         # )
#         # username = GlobalUserModel.normalize_username(username)
#         user = self.model(email=email, **extra_fields)
#         user.password = make_password(password)
#         user.save(using=self._db)
#         return user

#     def create_user(self, username, email=None, password=None, **extra_fields):
#         extra_fields.setdefault("is_staff", False)
#         extra_fields.setdefault("is_superuser", False)
#         return self._create_user(username, email, password, **extra_fields)

#     def create_superuser(self, username, email=None, password=None, **extra_fields):
#         extra_fields.setdefault("is_staff", True)
#         extra_fields.setdefault("is_superuser", True)

#         if extra_fields.get("is_staff") is not True:
#             raise ValueError("Superuser must have is_staff=True.")
#         if extra_fields.get("is_superuser") is not True:
#             raise ValueError("Superuser must have is_superuser=True.")

#         return self._create_user(username, email, password, **extra_fields)

         

# class User(AbstractUser , PermissionsMixin):
#     email=models.EmailField(unique=True)
#     USERNAME_FIELD='email'
#     objects=UserManager()








# class Test(models.Model):
#     title=models.CharField(max_length=100)
#     body=models.TextField(max_length=200)
#     autheur = models.ForeignKey('autheur', on_delete=models.CASCADE, related_name='tests')



# class Autheur(models.Model):
#     nom=models.CharField(max_length=100, null=False)
#     email=models.EmailField(unique=True, max_length=20)
#     password=models.CharField(max_length=100  , null=False)


