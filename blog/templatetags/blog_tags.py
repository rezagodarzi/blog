from django import template
from ..models import Post,Comment,User
from django.db.models import Count,Max,Min
from markdown import markdown
from django.utils.safestring import mark_safe
import re


register = template.Library()


@register.simple_tag()
def total_posts() :
  return Post.published.count()


@register.simple_tag()
def total_comments() :
  return Comment.objects.filter(active=True).count()


@register.simple_tag()
def last_post_date() :
  return Post.published.last().publish


@register.inclusion_tag('partials/latest_posts.html')
def latest_posts(count=4) :
  l_posts = Post.published.order_by('-publish')[:count]
  context = {'l_posts':l_posts}
  return context


#ملاک محبوبیت پست فرضا تعداد کامنت در نظر گرفته شده
@register.simple_tag()
def most_popular_posts(count=5) :
  return Post.published.annotate(comments_count=Count('comments')).order_by(
    '-comments_count')[:count]


@register.filter(name='markdown')
def to_markdown(text) :
  return mark_safe(markdown(text))


@register.simple_tag
def more_reading_time():
    return Post.published.order_by('-reading_time').first()


@register.simple_tag
def less_reading_time():
    return Post.published.order_by('reading_time').first()


@register.filter(name='no_bad')
def no_bad(text):
  if not text:
    return ""

  bad_words = ['hoy', 'fuck']

  for word in bad_words:
    pattern = re.compile(re.escape(word), re.IGNORECASE)
    text = pattern.sub('*' * len(word), text)

  return mark_safe(markdown(text))


@register.simple_tag()
def user_with_most_post(count=5) :
  return User.objects.annotate(posts_count=Count('user_posts')).order_by(
    '-posts_count')[:count]