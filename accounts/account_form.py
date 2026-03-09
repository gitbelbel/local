from django.contrib.auth.forms  import UserCreationForm
from django.contrib.auth.models import User
from deploiement.models import Profiles
from django.forms import ModelForm
class SignUpForm(UserCreationForm):

    class Meta:
        model = User
        # fields = '__all__'
        fields = {'username', 'email',  'password1', 'password2'}


class ProfileForm(ModelForm):
    # valide = forms.CheckboxInput()

    # valide = forms.CheckboxInput(
    #     widget = forms.CheckboxInput,
    #     help_text = "<strong>Note:</strong> Labels surround all the options for much larger click areas and a more usable form.",
    # )


    class Meta:
        model = Profiles
        fields='__all__'