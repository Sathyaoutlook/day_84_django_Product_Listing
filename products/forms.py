from django import forms

class ProductSearchForm(forms.Form):
    query = forms.CharField(required=False, label='Search')
    min_price = forms.DecimalField(required=False, min_value=0, label='Min Price')
    max_price = forms.DecimalField(required=False, min_value=0, label='Max Price')
    is_available = forms.ChoiceField(
        required=False,
        choices=(('', 'Any'), ('1', 'Available'), ('0', 'Unavailable')),
        label='Availability'
    )
