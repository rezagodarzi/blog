from django.urls import path
from . import views
from django.conf.urls.static import static
from django.conf import settings
from django.contrib.auth import views as auth_views


app_name = 'blog'


urlpatterns = [
  path('',views.index,name='index'),
  path('posts/',views.post_list,name='post_list'),
  path('posts/<str:category>/',views.post_list,name='post_list_category'),
  #path('posts/',views.PostListView.as_view(),name='post_list'),
  path('posts/detail/<int:pk>/',views.post_detail,name='post_detail'),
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
  path('login/',auth_views.LoginView.as_view(),name='login'),
  path('logout/',views.log_out,name='logout'),
  path('password_change/',auth_views.PasswordChangeView.as_view(success_url='done'),name='password_change'),
  path('password_change/done/',auth_views.PasswordChangeDoneView.as_view(),name='password_change_done'),
  path('password_reset/',auth_views.PasswordResetView.as_view(success_url='done'),name='password_reset'),
  path('password_reset/done/',auth_views.PasswordResetDoneView.as_view(),name='password_reset_done'),
  path('password_reset/<uidb64>/<token>/',auth_views.PasswordResetConfirmView.as_view(success_url='/password_reset/complete/'),name='password_reset_confirm'),
  path('password_reset/complete/',auth_views.PasswordResetCompleteView.as_view(),name='password_reset_complete'),
  path('register/',views.register,name='register'),
  path('account/edit/',views.edit_account,name='edit_account'),
  path('posts/user/detail/',views.user_detail,name='user_detail'),



]


urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)