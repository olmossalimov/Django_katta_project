from django.urls import path
from .views import all_news, detail, home_page_view, contact_us

urlpatterns = [

    path('', home_page_view, name='home_page_view'),
    path('new/', all_news, name='all_news'),
    path('news/<int:id>/', detail, name='detail' ),
    path('contact-us/', contact_us, name='contact_us')
]