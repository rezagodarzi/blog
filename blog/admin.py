from django.contrib import admin
from .models import *


class ImageInline(admin.TabularInline) :
  model = Image
  extra = 1


class CommentInline(admin.TabularInline) :
  model = Comment
  extra = 0


@admin.register(Post)
class PostAdmin(admin.ModelAdmin) :
  list_display = ['title','author','publish','status','category']
  ordering = ['title','publish']
  list_filter = ['status','author','publish']
  search_fields = ['title','description']
  raw_id_fields = ['author']
  prepopulated_fields = {'slug':['title']}
  list_editable = ['status','category']
  inlines = [ImageInline,CommentInline]


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin) :
    list_display = ['name' , 'subject' , 'phone']


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin) :
    list_display = ['post','name','created','active']
    list_filter = ['active','created','updated']
    search_fields = ['name','body']
    list_editable = ['active']


@admin.register(Image)
class ImageAdmin(admin.ModelAdmin) :
  list_display = ['post','title','description']


@admin.register(Account)
class AccountAdmin(admin.ModelAdmin) :
  list_display = ['user','date_of_birth','bio','job','photo']