from django.contrib.auth import logout
from django.contrib.auth import authenticate
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .ai_engine import get_bot_response
from .models import ChatHistory
from django.contrib.auth.decorators import login_required
@login_required(login_url='login')
def home(request):

    bot_response = ""
    user_message = ""

    if request.method == "POST":
        user_message = request.POST.get("message", "").strip()

        if user_message:
            bot_response = get_bot_response(user_message)

            ChatHistory.objects.create(
                user_message=user_message,
                bot_response=bot_response
            )
        else:
            bot_response = "Please enter a healthcare question."

    chat_history = ChatHistory.objects.order_by("-created_at")

    return render(
        request,
        "chatbot/index.html",
        {
            "user_message": user_message,
            "bot_response": bot_response,
            "chat_history": chat_history
        }
    )


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = UserCreationForm()

    return render(
        request,
        "chatbot/register.html",
        {"form": form}
    )
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect("home")

    return render(request, "chatbot/login.html")
def logout_view(request):
    logout(request)
    return redirect("login")