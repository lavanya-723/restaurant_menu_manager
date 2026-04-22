from django import forms
from .models import Food
class FoodForm(forms.ModelForm):
    class Meta:
        model =Food
        fields = "__all__"

        widgets={
            'image':forms.FileInput(attrs={'class':'form-control bg-secondary m-1'}),
            'name':forms.TextInput(attrs={'class':'form-control m-2'}),
            'price':forms.NumberInput(attrs={'class':'form-control m-2'}),
            'category':forms.RadioSelect(attrs={'class':'m-2'}),
            'isprepared':forms.CheckboxInput(attrs={'class':'m-2'}),
            'description':forms.Textarea(attrs={'class':'form-control m-2'}),
        }