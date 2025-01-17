from django.urls import path,include
# from rest_framework.routers import DefaultRouter
from .import views
from rest_framework_simplejwt.views import (
    
    TokenRefreshView,
)

# post_router=DefaultRouter()
# post_router.register(r'tests', views.TestViewSet)


# post_router.register(r'autheur', views.AutheurViewSet)

# post_router.register(r'afficheAllTestFromAutheur', AfficheAllArticlebyAutheurViewSet.as_view({'get': 'list'}) , basename="AfficheAllArticlebyAutheurViewSet")

# urlpatterns =post_router.urls
urlpatterns=[

    path('cretaeNewLivre/',views.CreateNewLivre.as_view()),
    path('ListLivreView/', views.ListLivreView.as_view()),
    # path('login/', views.LoginView.as_view()),
    # path('login/', views.LoginView.as_view()),
    path('AddUserView/', views.AddUserView.as_view()),
    path('api-auth', include('rest_framework.urls')),
     path('token/', views.LoginView.as_view(), name='token_obtain_pair'),
    # path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('emprunt/', views.EmprunteLivreView.as_view(), name="emprute"),
    path('historyBooks/<int:pk>/', views.historyBooks),
    path('listLivreEmprunter/', views.listLivreEmprunter.as_view()),
    path('retourLivre/<int:pk>/', views.retourLivreView),
    path('listUser/', views.listUserView),
    path('viewDetailsBook/<int:pk>/', views.viewDetailsBook),










    

]