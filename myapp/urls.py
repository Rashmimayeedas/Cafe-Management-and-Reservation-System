from django.urls import path
from.views import*
urlpatterns = [
    
    path('home/',homepage,name='home'),
    path('about/',aboutpage,name='about'),
    path('contact/',contactpage,name='contact'),
    path('menu/',menupage,name='menu'),
    path('reservation/',reservationpage,name='reservation'),
    path('service/',servicepage,name='service'),
    path('testimonial/',testimonialpage,name='testimonial'),

    path('login/', login_view, name='login_view'),
    path('logout/', logout_view, name='logout_view'),
    path('signup/', register_view, name='signup'),
    

]
