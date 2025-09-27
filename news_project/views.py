from django.shortcuts import render, get_object_or_404
from .models import News, Category, Contacts
from .forms import ContactForm
from django.http import HttpResponse
from django.views.generic import TemplateView, UpdateView, DeleteView, CreateView
from django.urls import reverse_lazy


def all_news(request):
    all_news = News.objects.filter(status=News.Status.Published)
    context = {
        'news': all_news
    }
    return render(request, 'news/all.html', context)


def detail(request, news):
    try:
        new = News.objects.get(slug=news, status=News.Status.Published)
        categories = Category.objects.all()
        context = {
            'new': new,
            'categories': categories
        }
        return render(request, 'news/one.html', context)
    except News.DoesNotExist:
        
        return render(request, 'news/404.html', {})



def home_page_view(request):
    categories = Category.objects.all()
    for category in categories:
        if category.name.lower() == "sport":
            cat_name = category.id
        if category.name.lower() == "jahon":
            cat_jahon = category.id
        if category.name.lower() == "technology":
            cat_technology = category.id

    news = News.objects.filter(status=News.Status.Published)[:6]

    thelast_sport_news = News.objects.select_related("Category").filter(
        status=News.Status.Published, Category=cat_name).order_by("-published_at")[0]
    sport_news = News.objects.select_related("Category").filter(
        status=News.Status.Published, Category=cat_name).order_by("-published_at")[1:]

    thelast_jahon_news = News.objects.select_related("Category").filter(
        status=News.Status.Published, Category=cat_jahon).order_by("-published_at")[0]
    jahon_news = News.objects.select_related("Category").filter(
        status=News.Status.Published, Category=cat_jahon).order_by("-published_at")[1:]

    thelast_technology_news = News.objects.select_related("Category").filter(
        status=News.Status.Published, Category=cat_technology).order_by("-published_at")[0]
    technology_news = News.objects.select_related("Category").filter(
        status=News.Status.Published, Category=cat_technology).order_by("-published_at")[1:]

    thelast_uzbek_news = News.objects.select_related("Category").filter(
        status=News.Status.Published, Category=1).order_by("-published_at")[0]
    uzbek_news = News.objects.select_related("Category").filter(
        status=News.Status.Published, Category=1).order_by("-published_at")[1:]

    context = {
        'categories': categories,
        'news': news,
        'thelast_sport_news': thelast_sport_news,
        'sport_news': sport_news,
        'jahon_news': jahon_news,
        'thelast_jahon_news': thelast_jahon_news,
        'thelast_technology_news': thelast_technology_news,
        'technology_news': technology_news,
        'thelast_uzbek_news': thelast_uzbek_news,
        'uzbek_news': uzbek_news,
    }
    return render(request, 'news/home.html', context)


class contact_us(TemplateView):
    template_name = 'news/contact.html'

    def get(self, request, *args, **kwargs):
        form = ContactForm()
        context = {
            'form': form  # <-- format emas, form
        }
        return render(request, 'news/contact.html', context)

    def post(self, request, *args, **kwargs):
        form = ContactForm(request.POST)
        if request.method == "POST" and form.is_valid():
            form.save()
            return HttpResponse("Ma'lumotlaringiz muvaffaqiyatli yuborildi, rahmat!\n\n<a href='/'>ASOSIY SAHIFA</a>")
        context = {
            'form': form
        }
        return render(request, 'news/contact.html', context)


def categories_list(request):
    categories = Category.objects.all()
    context = {
        'categories': categories
    }
    return render(request, 'news/categories.html', context)


def category_news(request, name):
    category = get_object_or_404(Category, name__iexact=name)
    category_news = News.objects.filter(Category=category)  # ForeignKey nomi "Category"
    categories = Category.objects.all()
    context = {
        'category': category,
        'category_news': category_news,
        'categories': categories
    }
    return render(request, 'news/category_news.html', context)


def for_base_html(request):
    categories = Category.objects.all()
    news = News.objects.all()
    context = {
        "categories": categories,
        'news': news
    }
    return render(request, 'news/base.html', context)

class NewsUpdateView(UpdateView):
    model = News
    template_name = 'crud/update.html'
    fields = ('title', 'body', 'image', 'status', 'Category')
    context_object_name = 'yangilik'


class NewsDeleteView(DeleteView):
    model = News
    template_name = 'crud/delete.html'
    success_url = reverse_lazy('home_page_view')
    context_object_name = 'delete'
    
class NewsCreateView(CreateView):
    model = News
    template_name = 'crud/create.html'
    fields = ('title', 'slug', 'body', 'image', 'status', 'Category')