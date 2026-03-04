from django import forms

class Cartform(forms.Form):
    items=forms.CharField(max_length=30)
    quantity=forms.IntegerField()