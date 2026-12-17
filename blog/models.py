from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
from django.urls import reverse


class PublishedManager(models.Manager) :
  def get_queryset(self):
    return super().get_queryset().filter(status=Post.Status.PUBLISHED)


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

  def get_absolute_url(self):
    return reverse('blog:post_detail',args=[self.id])

  def __str__(self):
    return self.title

  class Meta:
    ordering = ['-publish']
    indexes = [models.Index(fields=['-publish'])]

  objects = models.Manager()
  published = PublishedManager()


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