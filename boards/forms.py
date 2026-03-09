from django import forms
from .models import Topic, Board, Post

class NewBoardForm(forms.ModelForm):
    name = forms.CharField(widget=forms.Textarea(
        attrs={'rows':5,'placeholder':'Discussion'}
    ))

    class Meta:
        model = Board
        fields = ['name']


class NewTopicForm(forms.ModelForm):
    message = forms.CharField(widget=forms.Textarea(
        attrs={'rows':5,'placeholder':'What is on your mind?'}
    ),
    max_length=4000,
    help_text='The max length of the text is 4000')

    class Meta:
        model = Topic
        fields = ['message']

class NewPostForm(forms.ModelForm):
    message = forms.CharField(widget=forms.Textarea(
        attrs={'rows':5,'placeholder':'Votre post'}
    ),
    max_length=4000,
    help_text='The max length of the text is 4000')

    class Meta:
        model = Post
        fields = ['message']