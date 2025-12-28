from django.urls import path,include
from marketplace.views import base,index,kheti,about,products,contact,moreaboutus,user_login,signup
urlpatterns = [
    path("base/", base, name="base"),
    path("index/", index, name="index"),
    path("kheti/", kheti, name="kheti"),
    path("user_login/", user_login, name="user_login"),
   # path("logout/", user_logout, name="logout"),
    path("signup/", signup, name="signup"),
    path("about/", about, name="about"),
    path("product/", products, name="product"),
    path("contact/", contact, name="contact"),
    path("moreaboutus/", moreaboutus, name="moreaboutus"),
    

]