from django import forms
from datetime import date
from .models import CustomUser, BookInfo


class SignUpForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-control'
    }))

    class Meta:
        model = CustomUser
        fields = ['username', 'password']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
        }




class LoginForm(forms.Form):
    username = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Username'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Password'
        })
    )


class BookForm(forms.ModelForm):
    class Meta:
        model = BookInfo
        fields = ['title', 'author', 'published_date','category', 'cover_image']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'author': forms.TextInput(attrs={'class': 'form-control'}),
            'published_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'cover_image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }

    # Prevent future dates
    def clean_published_date(self):
        published_date = self.cleaned_data.get('published_date')
        if published_date and published_date > date.today():
            raise forms.ValidationError("Published date cannot be in the future.")
        return published_date

    # Prevent numbers-only book title
    def clean_title(self):
        title = self.cleaned_data.get('title')
        if title.isdigit():
            raise forms.ValidationError("Book title cannot be only numbers.")
        return title

    # Prevent numbers-only author name
    def clean_author(self):
        author = self.cleaned_data.get('author')
        if author.isdigit():
            raise forms.ValidationError("Author name cannot be only numbers.")
        return author


