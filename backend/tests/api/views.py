from django.http import HttpResponse
from django.shortcuts import redirect
from rest_framework.response import Response
from rest_framework import generics
from rest_framework.decorators import api_view 
# from rest_framework.exceptions import AuthenticationFailed 
from rest_framework.views import APIView
# from django.contrib.auth import authenticate
from rest_framework import status
from ..models import Emprunts, Livre, User
from .serializers import AddUserSerializer, CreateNewLivreSerializer, EmprunteLivreSerializer, HistoryLivreEmprunterSeializer, ListLivreSerializer, LoginSerializer, RetourLivreSerialiser, UtilisateurSerializer, listLivreEmprunterSeializer 


from rest_framework_simplejwt.tokens import RefreshToken

from rest_framework.permissions import IsAuthenticated



from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken




class LoginView(APIView):
 

    def post(self, request):
 
        serializer = LoginSerializer(data=request.data)

       
        if serializer.is_valid():
            user = serializer.validated_data['user']  
           
            token = RefreshToken.for_user(user)

            data = {
                "email": user.email,
                "id": user.id,
                "token": {
                    "refresh": str(token),
                    "access": str(token.access_token)
                }
            }
            return Response(data)

      
        return Response(serializer.errors, status=400)



class CreateNewLivre(APIView):


    def post(self, request, *args, **kwargs):
            
            serializer=CreateNewLivreSerializer(data=request.data)

            if serializer.is_valid():
                  serializer.save()
                  return Response(serializer.data)
            
            return Response(serializer.errors)


        



class AddUserView(APIView):
      
      def post(self, request, *args , **kwargs):
            
            serializer=AddUserSerializer(data=request.data)

            if serializer.is_valid():
                  serializer.save()
                  return Response(serializer.data)
            
            return  Response(serializer.errors)
                  


class ListLivreView(APIView):
    
      
      def get(self, request):
        listLivre=Livre.objects.all()
        serializer=ListLivreSerializer(listLivre, many=True)

        return Response(serializer.data)


        
              



class EmprunteLivreView(APIView):
     
     def post(self, request):
          
          idLivre=request.data.get('id_livreEmprunter')
          idUser=request.data.get('id_User')

          livreEmprunter=Emprunts.objects.filter(id_livreEmprunter=idLivre , id_User=idUser , date_Retour=None).all()
          if livreEmprunter.exists():
                 return Response({'msg':"tu peut pas emprunter le livre deux fois en meme temps "})

          else :
            serializer=EmprunteLivreSerializer(data = request.data)
            if serializer.is_valid():
               livre=serializer.validated_data['id_livreEmprunter']

               if livre.nombre_dexemplaires_disponibles >0:
                    a=serializer.save()
                    a.set_date_Retour_Pro()
                    livre.nombre_dexemplaires_disponibles-=1
                    livre.save()
                    
                    return Response(serializer.data )
               else :
                    return Response({
                         'details':"Aucun Livre disponible"
                    })
          return Response(serializer.errors)
     


@api_view(['GET'])
def historyBooks(request,pk):
    try:
     bookEmprunt=Emprunts.objects.filter(id_User=pk).all()
    except Emprunts.DoesNotExist:
     return Response( {
          "Msg":"NO Book Found ..... "
     })
        
    serializer=HistoryLivreEmprunterSeializer(bookEmprunt, many=True)
    
        
    return Response(serializer.data)
   

     
     
          
               

class listLivreEmprunter(APIView):
     
     def get(self , request):
          allLivreEmprutnter=Emprunts.objects.all()
          serializer=listLivreEmprunterSeializer(allLivreEmprutnter, many=True)
          return Response(serializer.data)
          
           


@api_view(['PUT'])     
def retourLivreView(request, pk):
     if request.method== 'PUT':
          bookEmprunted=Emprunts.objects.get(id=pk)
          if bookEmprunted.date_Retour is None :
             bookEmprunted.retourl_livre()
             return Response({'msg': "livre est retouner par succes "})
         
          else :
           return Response({'msg':"deja retourner "})



         
           


@api_view(['GET'])
def viewDetailsBook(request, pk):
     if request.method=='GET':
          bookDetail=Livre.objects.get(id=pk)
          serializer=ListLivreSerializer(bookDetail)
          
          return Response(serializer.data)
          
          

@api_view(['GET'])
def listUserView(request) :
     if request.method == 'GET':
          dataUser=User.objects.all()
          userSerializer=UtilisateurSerializer(dataUser , many=True)
          return Response(userSerializer.data)


          
          
     





























































































# from rest_framework import viewsets
# from ..models import Test,Autheur
# from .serializers import AfficheAllArticlebyAutheurSerializer, TestSeriliazer,AutheurSerializer,countAuthuerSerilaizer

# from .serializers import CountAuthuerSerializer,CountAutheurSerializer
# from rest_framework.response import Response
# class CreateAutheurView(generics.CreateAPIView):
#     model=Autheur
#     serializer_class=AutheurSerializer


# class UpdateAutheurView(generics.UpdateAPIView):
#     model=Autheur
#     serializer_class=AutheurSerializer
#     lookup_url_kwarg='id_Update_Authuer'
#     def get_queryset(self):
#         return super(Autheur.objects.all())

# class AutheurViewSet(generics.ListAPIView):
#     queryset=Autheur.objects.all()
#     serializer_class=AutheurSerializer

# class AutheurDetailsViewSet(generics.RetrieveAPIView):
#     queryset=Autheur.objects.all()
#     serializer_class=AutheurSerializer
#     lookup_url_kwarg='id_Autheur'


# class TextViewSet(generics.ListAPIView):
#     queryset=Test.objects.all()
#     serializer_class=TestSeriliazer




# class AfficheAllArticlebyAutheurViewSet(generics.ListAPIView):
#     queryset=Test.objects.all()
#     serializer_class=AfficheAllArticlebyAutheurSerializer




# class CountAutheurView(generics.ListAPIView):
#     # Model=Autheur
#     queryset=Autheur.objects.all()
#     serializer_class=CountAuthuerSerializer

# class CoauntAutheurView(generics.ListAPIView):
#     # Model=Autheur
#     queryset=Autheur.objects.all()
#     serializer_class=CountAutheurSerializer


# class CountAutheurView(APIView):
#     def get(self, request, *args, **kwargs):
#         # Calculer le nombre total d'auteurs dans la base de données
#         total_users= Autheur.objects.count()
#         serializer_class=CountAutheurSerializer(total_users,many=False)
#         # Passer cette valeur au serializer
#         # serializer = CountAutheurSerializer(total_users, many=False)
        
#         # Retourner la réponse
#         return Response(serializer_class.data)

# class TotatAutheurView(generics.ListAPIView):
#     def  get(self, request, *args, **kwargs):
            
#             total_users=Autheur.objects.count()
#             return Response({'total_users':total_users})

# class TestViewSet(ModelViewSet):
#     queryset=Test.objects.all()
#     # queryset = Test.objects.select_related('autheur').all() 
#     serializer_class=TestSeriliazer


# class AddArticleViewSet():
#     queryset=Test.


# class AutheurViewSet(ModelViewSet):
#     queryset=Autheur.objects.all()
#     serializer_class=AutheurSerializer


# class AfficheAllArticlebyAutheurViewSet(ModelViewSet):
   
#     serializer_class=AfficheAllArticlebyAutheurSerializer
           
#     def get_queryset(self):
        
#         autheur_id=self.kwargs.get('autheur_id')
#         return Test.objects.filter(autheur__id=autheur_id)