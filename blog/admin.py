from django.contrib import admin
from .models import *


@admin.register(Post)
class PostAdmin(admin.ModelAdmin) :
  list_display = ['title','author','publish','status']
  ordering = ['title','publish']
  list_filter = ['status','author','publish']
  search_fields = ['title','description']
  raw_id_fields = ['author']
  prepopulated_fields = {'slug':['title']}
  list_editable = ['status']


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin) :
    list_display = ['name' , 'subject' , 'phone']


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin) :
    list_display = ['post','name','created','active']
    list_filter = ['active','created','updated']
    search_fields = ['name','body']
    list_editable = ['active']