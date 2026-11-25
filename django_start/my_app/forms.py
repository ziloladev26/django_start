from django import forms
from .models import Post, Talaba, Comment  # models.py dagi modelingiz nomi


class TalabaForm(forms.ModelForm):
    class Meta:
        model = Talaba
        fields = "__all__"  # yoki ['maydon1', 'maydon2']


class TalabaForm(forms.ModelForm):
    class Meta:
        model = Talaba
        fields = ["ism", "yosh", "kurs"]


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["sarlavha", "matn", "status"]


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["ism", "email", "matn"]


class EmailShareForm(forms.Form):
    ism = forms.CharField(max_length=100, label="Ismingiz")
    email = forms.EmailField(label="Sizning emailingiz")
    qabul_qiluvchi_email = forms.EmailField(
        label="Qabul qiluvchining emailingiz"
    )
    izoh = forms.CharField(
        required=False, widget=forms.Textarea, label="Izoh (ixtiyoriy)"
    )
