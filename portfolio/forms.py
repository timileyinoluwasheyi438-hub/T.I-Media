from django import forms


class ContactForm(forms.Form):
    """Contact form for the contact page."""
    name = forms.CharField(
        max_length=200,
        widget=forms.TextInput(attrs={
            'placeholder': 'Your name',
            'class': 'form-input'
        })
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'placeholder': 'your@email.com',
            'class': 'form-input'
        })
    )
    project_type = forms.ChoiceField(
        choices=[
            ('', 'Select project type'),
            ('music_video', 'Music Video'),
            ('documentary', 'Documentary'),
            ('brand_film', 'Brand Film'),
            ('commercial', 'Commercial'),
            ('color_grade', 'Color Grade Only'),
            ('other', 'Other'),
        ],
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    budget = forms.ChoiceField(
        choices=[
            ('', 'Budget range'),
            ('under_5k', 'Under $5,000'),
            ('5k_10k', '$5,000 - $10,000'),
            ('10k_25k', '$10,000 - $25,000'),
            ('25k_plus', '$25,000+'),
            ('flexible', 'Flexible / TBD'),
        ],
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    message = forms.CharField(
        widget=forms.Textarea(attrs={
            'placeholder': "Tell me about your project — the story, the deadline, the feeling you're going for...",
            'class': 'form-textarea',
            'rows': 6
        })
    )