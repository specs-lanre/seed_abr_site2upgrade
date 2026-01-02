from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.core.mail import send_mail, BadHeaderError
from django.http import HttpResponse
from django.core.files.storage import FileSystemStorage
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponseNotAllowed

from .models import AccountCreation
from .forms import (
    AccountCreationForm,
    ContactForm,
    CustomUserCreationForm
)


# Create your views here.

def Index(request):
    data = {'pagetitle':"Capital Holdings"}
    return render(request, "index.html", data)
    
def About(request):
    data = {"pagetitle":"Capital Holdings",
    "subtitle":"About Capital Holdings"}
    return render(request,"about.html",data)
    
def Service(request):
    data = {"pagetitle":"Capital Holdings",
    "subtitle":"Capital Holdings Services"}
    return render(request,"service.html",data)
 

def Contact(request):
    

    return render(request, 'contact.html', {
        "pagetitle": "Capital Holdings",
        "subtitle": "Contact Us",
        
    })


from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm


def CustomLogin(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)

            # ✅ Redirect based on user type
            if user.is_staff:
                return redirect('/dashboard/')
            else:
                return redirect('/personalacc/')
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()

    return render(request, 'registration/login.html', {
        'form': form,
        'pagetitle': 'Login',
        'subtitle': 'Access your online account'
    })
  

  

def Signup(request):
    if request.user.is_authenticated:
        return redirect("/personalacc")

    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("/create")
    else:
        form = CustomUserCreationForm()

    data = {
        "pagetitle": "Capital Holdings",
        "subtitle": "Signup to open an account with us.",
        "form": form  
    }
    return render(request, "registration/signup.html", data)


@login_required
def Dashboard(request):
    if not request.user.is_staff:
        messages.error(request, "You are not authorized to view the staff dashboard.")
        return redirect('/')  # or wherever you want

    user_data = {
        "username": request.user.username,
        "email": request.user.email,
    }

    data = {
        "pagetitle": "Capital Holdings",
        "subtitle": "User Dashboard",
        "user_data": user_data
    }
    return render(request, "registration/dashboard.html", data)

  
    

    


def CreateAccount(request):
    form = AccountCreationForm(request.POST or None)
    data = {
        "pagetitle": "Capital Holdings",
        "subtitle": "Create Account",
        "form": form,
        
    }

    return render(request, "account/createaccount.html", data)
    
 
 
@login_required
def PostProfile(request):
    if request.method != "POST":
        return redirect('/create/')  # or HttpResponseNotAllowed(['POST'])

    # Prevent duplicate accounts
    if AccountCreation.objects.filter(user=request.user).exists():
        return redirect('/personalacc/')

    idf = request.FILES.get('id_image')

    AccountCreation.objects.create(
        user=request.user,
        account_id=request.POST.get('account_id'),
        firstname=request.POST.get('firstname'),
        lastname=request.POST.get('lastname'),
        account_type=request.POST.get('account_type'),
        deposit=request.POST.get('deposit'),
        date_of_birth=request.POST.get('date_of_birth'),
        marital_status=request.POST.get('marital_status'),
        address=request.POST.get('address'),
        occupation=request.POST.get('occupation'),
        country=request.POST.get('country'),
        email=request.POST.get('email'),
        phone=request.POST.get('phone'),
        next_of_kin=request.POST.get('next_of_kin'),
        relationship=request.POST.get('relationship'),
        id_means=request.POST.get('id_means'),
        id_image=idf,
    )

    return redirect("/account-success/")



        

@login_required
def PersonalAccount(request):
    account = AccountCreation.objects.filter(user=request.user).first()

    if not account:
        return redirect('/create/')

    data = {
        "pagetitle": "Capital Holdings",
        "subtitle": "Account Balance",
        "balance": account.deposit,
        "account_type": account.account_type,
        "firstname": account.firstname,
        "lastname": account.lastname
    }

    return render(request, "account/personal_acc.html", data)



def AccountSuccess(request):
    return render(request, 'account/account_success.html')



def admin_required(view):
    return user_passes_test(lambda u: u.is_staff)(view)

@admin_required
def ManageBalances(request):
    accounts = AccountCreation.objects.all()
    return render(request, 'account/manage_balance.html', {"accounts": accounts})

@admin_required
def EditBalance(request, account_id):
    account = get_object_or_404(AccountCreation, id=account_id)

    if request.method == "POST":
        new_balance = request.POST.get("balance")
        account.balance = new_balance
        account.save()
        return redirect("pages:manage_balance")  # ← FIXED

    return render(request, 'account/edit_balance.html', {"account": account})
