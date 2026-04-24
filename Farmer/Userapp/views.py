from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.http import HttpResponse
from .forms import UserForm
from django.contrib.auth import login, authenticate
import random
from . models import User


def addUser(request):
    form=UserForm()
    if request.method=="POST":
        print("Post")
        form=UserForm(request.POST)
        print("Post1")
        if form.is_valid():
            print("POst2")
            user_instance=form.save(commit=False)
            print(user_instance)
            otp=str(random.randint(100000,999999))
            print(otp)
            request.session['user_data']=request.POST.dict()

            request.session['otp']=otp
            request.session['email']=form.cleaned_data['email']


            send_mail(
                subject="Verify Your Mail",
                message=f"Here is your OTP \nOTP:{otp}",
                from_email="yog.esh.6g1a9@gmail.com",
                recipient_list=[form.cleaned_data['email']],
                fail_silently=False,

                        )

            return redirect ("/verify/")
        else:
            print("--- FORM ERRORS ---")
            print(form.errors)  # This shows which field failed
            print(form.non_field_errors())  # This shows general errors
            print("-------------------")
    template_name="adduser.html"
    context={"form":form}
    return render(request, template_name, context)

def verifyOTP(request):
    if request.method=="POST":
        user_opt=request.POST.get('otp')
        session_otp=request.session.get('otp')
        if user_opt==session_otp:
            data=request.session.get('user_data')
            print(data)
            form=UserForm(data)
            if form.is_valid():
                form.save()
                del request.session['otp']
                del request.session['user_data']

                return redirect("/login/")
            else:
                return render(request, "verify.html", {"error": "Invalid OTP. Try again."})

    return render(request, "verify.html")


def loginView(request):

    if request.method=="POST":
        un=request.POST.get("user")
        psw=request.POST.get("psw")
        user=authenticate(username=un,password=psw)
        print(user,un,psw)

        if user is not None:
            login(request,user)
            if user.role =="buyer":
                return HttpResponse("Buyer")
            elif user.role =='seller':
                return HttpResponse("Seller")

    template_name="login.html"
    context={}
    return render(request,template_name,context)


def show(request):
    user=User.objects.all()
    template_name="show.html"
    context={"user":user}
    return render(request,template_name,context)
# Create your views here.
