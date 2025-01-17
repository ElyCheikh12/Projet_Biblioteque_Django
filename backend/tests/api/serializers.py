from django.forms import IntegerField
from django.shortcuts import get_object_or_404
from rest_framework import serializers ,authentication
from ..models import Emprunts, Livre, User
from rest_framework.authentication import  authenticate
from django.contrib.auth.hashers import check_password


from django.contrib.auth import get_user_model
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework import serializers
from django.contrib.auth.models import User

from django.contrib.auth import authenticate
from rest_framework import serializers

from django.contrib.auth.hashers import make_password


from rest_framework_simplejwt.tokens import RefreshToken

from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        # Récupérer l'email et le mot de passe
        email = attrs.get('email')
        password = attrs.get('password')

        # Chercher l'utilisateur par email
        user = authenticate(email=email, password=password)

        # Si l'utilisateur n'existe pas ou les identifiants sont incorrects
        if user is None:
            raise serializers.ValidationError("Invalid credentials")

        # Si l'utilisateur existe, retourner l'utilisateur pour l'utiliser dans la vue
        attrs['user'] = user
        return attrs

        




class CreateNewLivreSerializer(serializers.ModelSerializer):
       
       class Meta:
              model=Livre
              fields='__all__'
       
       def validate(self , data):
              
              if data['nombre_dexemplaires_disponibles'] <0:
                     raise serializers.ValidationError('Eror the Number of Livre is Zero cant not add it ')
              
              if  data['annee_de_publication'].year >2024:
                     raise serializers.ValidationError("Cant  add the Livre because our date for axist is incorrect ..")
              
              return data
       
       def validate_titre(self, value):
              
              if Livre.objects.filter(titre=value).exists():
                     raise serializers.ValidationError("the titte is Deja Existe ....")
              return value
       


class ListLivreSerializer(serializers.ModelSerializer):
       class Meta:
              model=Livre
              fields='__all__'

          
              
              
       
class AddUserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)  # Le mot de passe est uniquement pour l'écriture.

    class Meta:
        model = get_user_model()
        fields =['email', 'names', 'password']

    def create(self, validated_data):
        # Récupère et hache le mot de passe avant de créer l'utilisateur
        password = validated_data.pop('password')

        # Crée l'utilisateur avec les autres champs
        user = super().create(validated_data)

        # Hache le mot de passe
        user.set_password(password)

        # Sauvegarde l'utilisateur avec le mot de passe haché
        user.save()

        return user


                    

                


class EmprunteLivreSerializer(serializers.ModelSerializer):
      data_Emprunter=serializers.DateTimeField(read_only=True)
      date_Retour_Pro=serializers.DateTimeField(read_only=True)
      class Meta:
            model=Emprunts
            fields=['id_User' , 'id_livreEmprunter' , 'data_Emprunter', 'date_Retour_Pro']

      def validate(self, data):
            id_user=data['id_User']
            id_livre=data['id_livreEmprunter']
       
            if id_user is None:
                  raise serializers.ValidationError(f"Error id_user ", {id_user} )
            
            if id_livre is None:
                  raise serializers.ValidationError("id_livre error ")
            
            return data


class RetourLivreSerialiser(serializers.ModelSerializer):
      class Meta:
            model=Emprunts
            fields=['date_Retour']

    
            



class listLivreEmprunterSeializer(serializers.ModelSerializer):

      class Meta:
            model=Emprunts
            fields='__all__'





class HistoryLivreEmprunterSeializer(serializers.ModelSerializer):
      id_livreEmprunter =ListLivreSerializer()
      class Meta:
            model=Emprunts
            fields=['id','id_livreEmprunter', 'id_User', 'data_Emprunter', 'date_Retour']

      

class UtilisateurSerializer(serializers.ModelSerializer):
      class Meta:
            model = get_user_model()
            fields='__all__'       
            





































# class AutheurSerializer(ModelSerializer):
#     class Meta:
#         model=Autheur
#         fields='__all__'


# class TestSeriliazer(ModelSerializer):
#     # autheur=AutheurSerializer()
#     class Meta:
#         model=Test
#         fields='__all__'




# class AfficheAllArticlebyAutheurSerializer(ModelSerializer):
#     autheur=AutheurSerializer()
#     # email=Autheur.EmailField()
#     class Meta:
#         model=Test
#         fields='__all__'



# class CountAuthuerSerilaizer(serializers.ModelSerializer):
#      total_users = serializers.SerializerMethodField()
#      class Meta:
#         model=Autheur
        
#         fields=['email','total_users']

#         def get_total_users(self, obj):
        
#           return Autheur.objects.count()
        

# class CountAuthuerSerializer(serializers.ModelSerializer):
#     total_users=serializers.SerializerMethodField()

#     class Meta:
#         model = Autheur
#         fields = ['email', 'total_users']  # Inclure 'total_users' et 'email' dans la réponse du serializer

#     def get_total_users(self, obj):
#         # Calculer le nombre total d'auteurs dans la base de données
#         return Autheur.objects.count()
    
# class CountAutheurSerializer(serializers.Serializer):
#     total_users = serializers.IntegerField()

#     def to_representation(self, instance):
#         # Calculer le nombre total d'auteurs dans la base de données
#         total_users = Autheur.objects.count()
#         # Retourner un dictionnaire avec la clé 'total_users' et sa valeur
#         return {'total_users': total_users}        
    




# class CountAutheurSerializer(serializers.Serializer):
#     total_users = serializers.IntegerField()

#     def to_representation(self, instance):
#         # Calculer le nombre total d'auteurs dans la base de données
#         total_users = instance  # Instance est passé à la vue avec la valeur de total_users
#         return {'total_users': total_users}