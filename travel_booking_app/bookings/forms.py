from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Profile, Booking, TravelOption
from django.utils import timezone

class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ('phone', 'city')

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ('number_of_seats',)

    def __init__(self, travel_option: TravelOption, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.travel_option = travel_option

    def clean_number_of_seats(self):
        seats = self.cleaned_data['number_of_seats']
        if seats <= 0:
            raise forms.ValidationError('Number of seats must be positive.')
        if seats > self.travel_option.available_seats:
            raise forms.ValidationError('Not enough seats available.')
        return seats

class FilterForm(forms.Form):
    type = forms.ChoiceField(choices=[('', 'Any'), ('Flight','Flight'), ('Train','Train'), ('Bus','Bus')], required=False)
    source = forms.CharField(required=False)
    destination = forms.CharField(required=False)
    date = forms.DateField(required=False, widget=forms.DateInput(attrs={'type': 'date'}))

    def filter_queryset(self, qs):
        t = self.cleaned_data.get('type')
        src = self.cleaned_data.get('source')
        dst = self.cleaned_data.get('destination')
        date = self.cleaned_data.get('date')

        if t:
            qs = qs.filter(type=t)
        if src:
            qs = qs.filter(source__icontains=src)
        if dst:
            qs = qs.filter(destination__icontains=dst)
        if date:
            qs = qs.filter(datetime__date=date)
        return qs
