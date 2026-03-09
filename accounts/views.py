from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login as auth_login
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
from django.views.generic import UpdateView
from django.contrib.auth.models import User
from deploiement.models import Profiles
from django.urls import reverse_lazy
from accounts.account_form import ProfileForm

from accounts.account_form import SignUpForm
# Create your views here.



# SIGN UP
def signup(request):
    if request.method == "POST":
        # form = SignUpForm(request.POST)   
        form = UserCreationForm(request.POST)   
        if form.is_valid():
            user = form.save()
            auth_login(request, user)

            # Ajouter un profile pour cet utilisateur
            return redirect('modProfile')
        else:
            valide = "NON VALIDE NON"
    # form = SignUpForm()
    form = UserCreationForm()
    return render(request, 'accounts/signup.html', {'form': form} )


# LOGIN
def login(request):
    form = UserCreationForm(request.POST) 
    if request.method == "POST":
        # form = SignUpForm()
        form = UserCreationForm()
    
    return render(request, 'accounts/login.html', {'form': form} )

@method_decorator(login_required, name='dispatch')
class UserUpdateView(UpdateView):
    model = User
    fields = ('first_name','last_name','email',)
    template_name = 'accounts/my_account.html'
    success_url = reverse_lazy('home')

    def get_object(self):
        return self.request.user
    

def listUser(request):
    userLogged = request.user
    # Utiliser la valeur de l'utilisateur ici
    # return render(request, 'my_template.html', {'ususerLoggeder': userLogged})

    users = User.objects.all()
    # users = Profiles.objects.all()
    return render(request, 'accounts/listUser.html', {'users': users, 'userLogged': userLogged})
    # return render(request, 'testo/pie_chart.html', {'labels': labels, 'data': data, })


# MODIF DEPLOIEMENT
def modProfile(request):
    pk = request.user.user_profile.id
    my_profile = Profiles.objects.get(id=pk)
    avatar = Profiles.objects.get(id=pk)
    form =ProfileForm(instance = my_profile)
    if request.method == 'POST':
        form =   ProfileForm(request.POST, request.FILES, instance=my_profile)  
        # form = ProfileForm(request.POST, instance=my_profile)
    if form.is_valid():
        form.save()
        return redirect('/home')
    context={'form': form, 'my_profile': my_profile}
    return render(request, 'accounts/modProfile.html', context)        



