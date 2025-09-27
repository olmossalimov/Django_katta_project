from django.shortcuts import render, redirect
from .forms import LoginForm
from django.http import HttpResponse
from django.contrib.auth import authenticate, login


def user_login(request):
    if request.method=="POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            user = authenticate(request, 
                                username = data['username'],
                                password = data['password'])
            if user is not None:
                if user.is_active:
                    login(request, user)
                    # return HttpResponse("Siz saytga muvaffaqiyatli kirdingiz!")
                    return redirect('home_page_view')
                else:
                    HttpResponse("SIz Saytga kirish huquqidan mahrum bolgansz!")
            else:
                return HttpResponse("Siz username yoki parolni xato kiritdingiz!")
        else:
            return HttpResponse("Tog'ri matn kiriting!")
    else:
        form = LoginForm()
    return render(request, 'registration/login.html', {'form':form})

