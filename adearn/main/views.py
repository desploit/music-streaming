from django.shortcuts import render, redirect, HttpResponse, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import User, Music

# Create your views here.



def home_page(request):
    pass

def delete_user(request, pk):
    user = get_object_or_404(User, pk=pk)
    
    if request.method == "POST":
        user.delete()
        messages.success(request, f'User " {user.username}" deleted successfully !')  # ✅ feedback
        return redirect('dashboard')
    return render(request, 'confirm_delete_user.html', {'user': user})

@login_required
@user_passes_test(lambda u: u.role == 'admin')
def dashboard(request):
    users = User.objects.filter(role='viewer' and 'artist')
    songs = Music.objects.all().count()
    viewers_count = User.objects.filter(is_staff= False, is_superuser=False).count()
    artist_count = User.objects.filter(role='artist').count()
    loged_in_user = request.user
    context = {
        "viewers_count":viewers_count,
        "artist_count":artist_count,
        "user":loged_in_user,
        "songs":songs,
        "users":users
    }
    return render(request, "main/dashboard.html", context)

def music_view(request):
    songs = Music.objects.all()
    context = {
        "songs":songs
    }
    return render(request, "main/music.html", context)

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if user.role == 'admin':
                return redirect('dashboard')
            elif user.role == 'artist':
                return HttpResponse("<h1>Artist dashboard coming soon!</h1>")
            else:
                return redirect('listener')
        else:
            messages.error(request,'wrong username or password')
            return redirect('login')
    return render(request, "main/login.html")

def register_view(request):
    if request.method == "POST":
        firstname = request.POST.get('firstname')
        lastname = request.POST.get('lastname')
        username = request.POST.get('username')
        phonenumber = request.POST.get('phonenumber')
        profile_picture = request.FILES.get('profile_picture')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        user_input_has_error = False

        if User.objects.filter(username=username).exists():
            user_input_has_error = True
            messages.warning(request, "username is aleardy registered on another account")
            return redirect('register')
        
        if password != password2:
            user_input_has_error = True
            messages.error(request, "password didin't match ")
            return redirect('register')
        if len(password) <= 5:
            user_input_has_error = True
            messages.error(request, "password must contain more than 5 characters")
            return redirect('register')
        if len(password) >= 10:
            user_input_has_error = True
            messages.error(request, "password must be less than ten characters")
            return redirect('register')
        
        if not user_input_has_error:
            new_user = User.objects.create_viewer(
                firstname=firstname,
                lastname=lastname,
                username=username,
                phonenumber=phonenumber,
                password=password,
                profile_picture=profile_picture
            )
            messages.success(request, "your account created successfully go back to login")
            return redirect('register')
    return render(request, "main/register.html")


def listen_music(request):
    songs = Music.objects.all().order_by('-created_at')  # latest first
    context = {"songs": songs}
    return render(request, "main/listen.html", context)


def upload_music(request):
    singers = User.objects.filter(role='artist')
    context = {
        "singers":singers
    }
    if request.method == "POST":
        title = request.POST.get('title')
        artist = request.POST.get('artist')
        music_file = request.FILES.get('audio_file')
        music_cover = request.FILES.get('cover_image')

        erro_during_upload = False

        if not title or not artist or not music_file:
            erro_during_upload = True
            messages.error(request, "Title, Artist, and Music file are required.")
            return redirect('upload_song')
        
        if Music.objects.filter(title=title).exists():
            erro_during_upload = True
            messages.error(request, "This title is already used. Please choose a different title.")
            return redirect('upload_song')
        
        try:
            singer = User.objects.get(username=artist)
        except User.DoesNotExist():
            form_input_has_error = True
            messages.error(request, "selected artist not found on database")
            return redirect("add-student")

        if not erro_during_upload:
            Music.objects.create(
                title=title,
                artist=singer,
                file=music_file,
                cover_image=music_cover,
                # uploaded_by=request.user
            )
            messages.success(request, "Music uploaded successfully!")
            return redirect('upload_song')
    return render(request, "main/upload_song.html", context)

def listener_dashboard(request):
    songs = Music.objects.all().order_by('-created_at')  # latest first
    context = {"songs": songs}
    return render(request, "main/listener_dashboard.html", context)

def analytics_view(request):
    return render(request, "main/analytics.html")

def logout_view(request):
    logout(request)
    return redirect("login")

def profile(request):
    pass
