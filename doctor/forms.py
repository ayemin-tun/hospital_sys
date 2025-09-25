from django import forms

from .models import Doctors


class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctors
        fields = '__all__'
        widgets= {
            'joining_date':forms.DateInput(attrs={'type':'date'}),
        }

    def clean(self):
        cleaned_data = super().clean();
        days_of_weeks = cleaned_data.get('days_of_weeks')
        if days_of_weeks < 1 or days_of_weeks > 6:
            raise forms.ValidationError("Day of week between 1 to 6")
        return cleaned_data