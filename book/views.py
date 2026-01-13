from django.shortcuts import render, redirect
from .models import BookInfo, CustomUser,Category
from .forms import SignUpForm, LoginForm, BookForm
from django.contrib.auth.hashers import check_password
from django.contrib.auth.hashers import make_password
from django.views.decorators.cache import never_cache

# ---------------- HOME ----------------
def home(request):
    books = BookInfo.objects.all()
    return render(request, 'home.html', {'books': books})


# ---------------- SIGNUP ----------------
def signup(request):
    form = SignUpForm()

    if request.method == 'POST':
        form = SignUpForm(request.POST)

        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            if CustomUser.objects.filter(username=username).exists():
                return render(request, 'signup.html', {
                    'form': form,
                    'error': 'Username already taken'
                })

            # Create + hash password
            user = CustomUser(
                username=username,
                password=make_password(password)  # 🔒 HASHED HERE
            )
            user.save()

            return redirect('login')

    return render(request, 'signup.html', {'form': form})



from django.contrib.auth.hashers import check_password

def user_login(request):
    form = LoginForm()

    if request.method == 'POST':
        form = LoginForm(request.POST)

        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            # Check user exists
            try:
                user = CustomUser.objects.get(username=username)
            except CustomUser.DoesNotExist:
                return render(request, 'login.html', {
                    'form': form,
                    'error': 'Username not found'
                })

            # Compare hash
            if not check_password(password, user.password):
                return render(request, 'login.html', {
                    'form': form,
                    'error': 'Wrong password'
                })

            # Save user to session manually
            request.session['user_id'] = user.id
            request.session['username'] = user.username

            return redirect('home')

    return render(request, 'login.html', {'form': form})


def user_logout(request):
    request.session.flush()
    return redirect('login')


# ---------------- login required decorator ----------------
def login_required(view_func):
    def wrapper(request, *args, **kwargs):
        if 'user_id' not in request.session:
            return redirect('login')
        return view_func(request, *args, **kwargs)
    return wrapper


@login_required
@never_cache
def create_book(request):
    form = BookForm()

    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return render(request, 'success.html')

    return render(request, 'create_book.html', {'form': form})

def list_books(request):
    category_id = request.GET.get('category')
    if category_id:
        books = BookInfo.objects.filter(category_id=category_id)
    else:
        books = BookInfo.objects.all()
    
    categories = Category.objects.all()  # for dropdown
    return render(request, 'list_books.html', {
        'books': books,
        'categories': categories,
        'selected_category': category_id
    })


@login_required
@never_cache
def edit_book(request, pk):
    book = BookInfo.objects.get(pk=pk)
    form = BookForm(instance=book)

    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES, instance=book)

        if form.is_valid():
            form.save()
            return redirect('list_books')

    return render(request, 'edit_book.html', {'form': form, 'book': book})


@login_required
@never_cache
def delete_book(request, pk):
    book = BookInfo.objects.get(pk=pk)
    book.delete()
    return redirect('list_books')
