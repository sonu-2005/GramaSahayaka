from django import forms

from .models import HelpRequest


class HelpRequestForm(forms.ModelForm):
    class Meta:
        model = HelpRequest
        fields = ['name', 'phone', 'category', 'urgency', 'location', 'description', 'language']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Your full name',
                'id': 'name',
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': '10-digit mobile number',
                'id': 'phone',
            }),
            'category': forms.Select(attrs={'class': 'form-input', 'id': 'category'}),
            'urgency': forms.Select(attrs={'class': 'form-input', 'id': 'urgency'}),
            'location': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Village, landmark, or GPS coordinates',
                'id': 'location',
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-input min-h-[120px]',
                'placeholder': 'Describe the situation — speak or type your request...',
                'id': 'description',
                'rows': 4,
            }),
            'language': forms.Select(attrs={'class': 'form-input', 'id': 'langSelect'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['language'].choices = [
            ('en-IN', 'English (India)'),
            ('hi-IN', 'Hindi'),
            ('kn-IN', 'Kannada'),
            ('te-IN', 'Telugu'),
            ('ta-IN', 'Tamil'),
        ]
        self.fields['phone'].required = False
