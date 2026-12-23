from django import forms
from .models import Comment,Post,User,Account


class TicketForm(forms.Form) :
  SUBJECT_CHOICESS = (
    ('پیشنهاد', 'پیشنهاد'),
    ('انتقاد', 'انتقاد'),
    ('گزارش', 'گزارش'),
  )
  message = forms.CharField(widget=forms.Textarea,required=True)
  name = forms.CharField(max_length=250,required=True)
  email = forms.EmailField()
  phone = forms.CharField(max_length=11,required=True)
  subject = forms.ChoiceField(choices=SUBJECT_CHOICESS)

  def clean_phone(self):
    phone = self.cleaned_data['phone']
    if phone :
      if not phone.isnumeric():
        raise forms.ValidationError('phone number is not numeric!')
      else :
        return phone


class CommentForm(forms.ModelForm) :
  def clean_name(self):
    name = self.cleaned_data['name']
    if name :
      if len(name)<3 :
        raise forms.ValidationError('name is short!')
      else:
        return name

  class Meta:
    model = Comment
    fields = ['name','body']


class PostForm(forms.ModelForm) :
  class Meta :
    model = Post
    fields = ['title','description','reading_time']


class SearchForm(forms.Form) :
  query = forms.CharField()

class CreatePostForm(forms.ModelForm) :
  image1 = forms.ImageField()
  image2 = forms.ImageField()
  class Meta :
    model = Post
    fields = ['title','description','reading_time','category']


#class LoginForm(forms.Form) :
#  username = forms.CharField(max_length=250,required=True)
#  password = forms.CharField(max_length=250,required=True,widget=forms.PasswordInput)


class UserRegisterForm(forms.ModelForm) :
  password = forms.CharField(max_length=20,widget=forms.PasswordInput,label='password')
  password2 = forms.CharField(max_length=20,widget=forms.PasswordInput,label='repeat password')

  class Meta :
    model = User
    fields = ['username','first_name','email']

  def clean_password2(self):
    cd = self.cleaned_data
    if cd['password'] != cd['password2'] :
      raise forms.ValidationError('رمز ها مطابقت ندارند !')
    return cd['password2']

class UserEditForm(forms.ModelForm):
  class Meta:
    model = User
    fields = ['first_name', 'last_name', 'email']


class AccountEditForm(forms.ModelForm):
  class Meta:
    model = Account
    fields = ['date_of_birth', 'bio', 'job', 'photo']