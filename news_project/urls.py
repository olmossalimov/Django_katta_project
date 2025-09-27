from django.urls import path
from .views import all_news, detail, home_page_view, contact_us, \
categories_list, category_news
from .views import NewsUpdateView, NewsDeleteView, NewsCreateView

urlpatterns = [
    path('news/create/', NewsCreateView.as_view(), name='news_create'),
    path('', home_page_view, name='home_page_view'),
    path('news/', all_news, name='all_news'),
    path('news/<slug:news>/', detail, name='detail'),
    path('news/<slug>/update/', NewsUpdateView.as_view(), name='update_news'),
    path('news/<slug>/delete/', NewsDeleteView.as_view(), name='delete_news'),
    path('contact-us/', contact_us.as_view(), name='contact_us'),
    path('categories/', categories_list, name='categories'),
    path('category_news/<str:name>', category_news, name='category_news')
]