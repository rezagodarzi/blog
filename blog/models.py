from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
from django.urls import reverse
from django_resized import ResizedImageField
import os
from django.template.defaultfilters import slugify


class PublishedManager(models.Manager) :
  def get_queryset(self):
    return super().get_queryset().filter(status=Post.Status.PUBLISHED)


def image_upload_path(instance, filename):
    # گرفتن سال فعلی
    year = timezone.now().year
    # خروجی: images/2026/filename.jpg
    return os.path.join(str(year), filename)


class Post(models.Model):
  title = models.CharField(max_length=250)
  description = models.TextField()
  author = models.ForeignKey(User,on_delete=models.CASCADE,related_name='user_posts')
  reading_time = models.PositiveIntegerField()
  slug = models.SlugField(max_length=250)
  publish = models.DateTimeField(default=timezone.now)
  created = models.DateTimeField(auto_now_add=True)
  updated = models.DateTimeField(auto_now=True)
  class Status(models.TextChoices) :
    DRAFT = 'DF' , 'Draft'
    PUBLISHED = 'PB' , 'Published'
    REJECTED = 'RJ' , 'Rejected'

  status = models.CharField(max_length=2,choices=Status.choices,default=Status.DRAFT)
  CATEGORY_CHOICES = (
  ('تکنولوژی','تکنولوژی'),
  ('زبان برنامه نویسی','زبان برنامه نویسی'),
  ('هوش مصنوعی','هوش مصنوعی'),
  ('بلاکچین','بلاکچین'),
  ('سایر','سایر'),
  )
  category = models.CharField(max_length=20,choices=CATEGORY_CHOICES,default='سایر')

  def get_absolute_url(self):
    return reverse('blog:post_detail',args=[self.id])

  def __str__(self):
    return self.title

  class Meta:
    ordering = ['-publish']
    indexes = [models.Index(fields=['-publish'])]

  objects = models.Manager()
  published = PublishedManager()

  def save(self,*args,**kwargs) :
    if not self.slug :
      self.slug = slugify(self.title)
    super().save(*args,**kwargs)

  def delete(self,*args,**kwargs):
    for img in self.images.all() :
      storage,path = img.image_file.storage,img.image_file.path
      storage.delete(path)
    super().delete(*args,**kwargs)


class Ticket(models.Model) :
  message = models.TextField()
  name = models.CharField(max_length=250)
  email = models.EmailField()
  phone = models.CharField(max_length=11)
  subject = models.CharField(max_length=250)

  def __str__(self):
    return self.subject


class Comment(models.Model) :
  post = models.ForeignKey(Post,on_delete=models.CASCADE,related_name='comments')
  name = models.CharField(max_length=250)
  body = models.TextField()
  created = models.DateTimeField(auto_now_add=True)
  updated = models.DateTimeField(auto_now=True)
  active = models.BooleanField(default=False)

  class Meta :
    ordering = ['created']
    indexes = [models.Index(fields=['created'])]

  def __str__(self):
    return f"{self.name} : {self.post}"


class Image(models.Model) :
  post = models.ForeignKey(Post,on_delete=models.CASCADE,related_name='images')
  title = models.CharField(max_length=250,null=True,blank=True)
  description = models.TextField(null=True,blank=True)
  created  = models.DateTimeField(auto_now_add=True)
  #image_file = models.ImageField(upload_to='post_images/')
  #image_file = ResizedImageField(upload_to='post_images/',size=[500,500],quality=75,
   #                              crop=['middle','center'])
  image_file = ResizedImageField(
    upload_to=image_upload_path,
    size=[500, 500],
    quality=75,
    crop=['middle', 'center']
  )

  class Meta :
    ordering = ['created']
    indexes = [models.Index(fields=['created'])]

  def __str__(self):
    return self.title if self.title else 'None'

  def delete(self,*args,**kwargs):
    storage,path = self.image_file.storage,self.image_file.path
    storage.delete(path)
    super().delete(*args,**kwargs)


class Account(models.Model) :
  user = models.OneToOneField(User,related_name='account',on_delete=models.CASCADE)
  date_of_birth = models.DateField(blank=True,null=True)
  bio = models.TextField(blank=True,null=True)
  photo = ResizedImageField(upload_to='account_images/',size=[500,500],quality=60
                            ,crop=['middle','center'],blank=True,null=True)
  job = models.CharField(max_length=250,blank=True,null=True)

  def __str__(self):
    return self.user.username