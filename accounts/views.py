from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib import auth

def login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = auth.authenticate(request, username= username, password= password)
        if user != None:
            auth.login(request, user)
            messages.success(request, 'شما وارد شدید')
            return redirect('dashboard')
        else: 
            messages.error(request, "اطلاعات نامعتبر", 'danger')
            return redirect('login')
    else: 
        return render(request, 'accounts/login.html') 

def register(request):
    if request.method == "POST":
        first_name= request.POST['first_name']
        last_name= request.POST['last_name']
        username= request.POST['username']
        email= request.POST['email']
        password= request.POST['password']
        password2= request.POST['password2']

        if password == password2:
            if User.objects.filter(email=email).exists():
                messages.error(request, "یک حساب در حال حاضر با این ایمیل، ساخته شده است", 'danger')
                return redirect('register')
            else: 
                if User.objects.filter(username=username).exists():
                    messages.error(request, "نام کاربری در دسترس نیست", 'danger')
                    return redirect('register')
                else: 
                    new_user = User.objects.create_user(
                        username,
                        email,
                        password,
                        first_name= first_name,
                        last_name= last_name
                    )
                    new_user.save()
                    messages.success(request, "ثبت نام با موفقیت انجام شد. حالا میتوانید وارد شوید")
                    return redirect('login')
        else:
            messages.error(request, "رمزعبور اشتباه است", 'danger')
            return redirect('register')
    else: 
        return render(request, 'accounts/register.html') 

def dashboard(request):
    user = User.objects.get(pk= request.user.id)
    user_contacts = user.contacts.order_by('-contact_date')
    context = {
        'contacts': user_contacts,
    }
    return render(request, 'accounts/dashboard.html', context) 

def logout(request):
    if request.method == "POST":
        auth.logout(request)
        messages.info(request, 'کاربر خارج شد')
        return redirect('login')
