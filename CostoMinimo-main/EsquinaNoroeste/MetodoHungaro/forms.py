# MetodoHungaro/forms.py

from django import forms

class MatrixForm(forms.Form):
    n = forms.IntegerField(
        label='Tamaño de la matriz (n x n)',
        min_value=2,
        max_value=40,
        widget=forms.NumberInput(attrs={
            'min': '2',
            'max': '40',
            'step': '1',
            'placeholder': 'Ej: 5',
            'class': 'block w-full pl-3 pr-10 py-2 text-base border-gray-300 focus:outline-none focus:ring-indigo-500 focus:border-indigo-500 sm:text-sm rounded-md'
        })
    )

    def clean(self):
        cleaned_data = super().clean()
        n = cleaned_data.get("n")
        if n and n > 40:
            raise forms.ValidationError("El tamaño máximo permitido es 40.")
        return cleaned_data