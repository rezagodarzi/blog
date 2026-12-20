from django.urls import path
from . import views
from django.conf.urls.static import static
from django.conf import settings


app_name = 'blog'


urlpatterns = [
  path('',views.index,name='index'),
  #path('posts/',views.post_list,name='post_list'),
  path('posts/',views.PostListView.as_view(),name='post_list'),
  path('posts/<int:pk>/',views.post_detail,name='post_detail'),
  #path('posts/<pk>/',views.PostDetailView.as_view(),name='post_detail'),
  path('ticket/',views.ticket,name='ticket'),
  path('posts/<post_id>/comments/',views.post_comment,name='post_comment'),
  path('post_create/',views.post_create,name='post_create'),
  path('search/',views.post_search,name='post_search'),
  path('image_search/',views.image_search,name='image_search'),
  path('profile/',views.profile,name='profile'),
  path('profile/create_post/',views.create_post,name='create_post'),
  path('profile/delete_post/<post_id>/',views.delete_post,name='delete_post'),
  path('profile/create_post/<post_id>/',views.edit_post,name='edit_post'),
  path('profile/delete_image/<image_id>/',views.delete_image,name='delete_image'),

]


urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)