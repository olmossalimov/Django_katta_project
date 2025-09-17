from django.shortcuts import render
from .models import News, Category, Contacts
from django.shortcuts import get_object_or_404
from .forms import ContactForm
from django.http import HttpResponse


# Create your views here.

def all_news(request):
    all_news = News.objects.all()
    context = {
        'news':all_news
    }
    return render(request, 'news/all.html', context)

def detail(request, id):
    new = get_object_or_404(News, id=id, status=News.Status.Published)
    context = {
        'new':new
    }
    return render(request, 'news/one.html', context)

def home_page_view(request):
    categories = Category.objects.all()
    for category in categories:
        if category.name.lower()=="sport":
            cat_name = category.id
        if category.name.lower()=="jahon":
            cat_jahon = category.id
        if category.name.lower()=="technology":
            cat_technology = category.id
    news = News.objects.filter(status=News.Status.Published)
    thelast_sport_news = News.objects.select_related("Category").filter(status=News.Status.Published, Category=cat_name).order_by("-published_at")[0]
    sport_news = News.objects.select_related("Category").filter(status=News.Status.Published, Category=cat_name).order_by("-published_at")[1:]
    thelast_jahon_news = News.objects.select_related("Category").filter(status=News.Status.Published, Category=cat_jahon).order_by("-published_at")[0]
    jahon_news = News.objects.select_related("Category").filter(status=News.Status.Published, Category=cat_jahon).order_by("-published_at")[1:]
    thelast_technology_news = News.objects.select_related("Category").filter(status=News.Status.Published, Category=cat_technology).order_by("-published_at")[0]
    technology_news = News.objects.select_related("Category").filter(status=News.Status.Published, Category=cat_technology).order_by("-published_at")[1:]

    print(sport_news)
    context = {
     'categories':categories,
     'news':news,
     'thelast_sport_news':thelast_sport_news,
     'sport_news':sport_news,
     'jahon_news':jahon_news,
     'thelast_jahon_news':thelast_jahon_news,
     'technology_news':technology_news,
     'thelast_technology_news':thelast_technology_news
     
    }
    return render(request, 'news/home.html', context)

def contact_us(request):
    form = ContactForm(request.POST or None )
    if request.method == 'POST' and form.is_valid():
        form.save()
        return HttpResponse("Malumotlaringiiz muvaffaqiyatli saqlandi raxmat! \n\n <a href='/'>Asosiy sahifa<a> ")
    context = {
        'form':form 
    }
    return render (request, 'news/contact.html', context)

def category_news(request, name):
    category = get_object_or_404(Category, name_iexact=name)
    category_news = News.objects.all().filter(category_name_iexact = category )
    context = {
        'category':category,
        'category_news':category_news
    }
    return render(request, 'news/category_news.html', context)


