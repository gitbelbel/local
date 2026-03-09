
from django.urls import path
#from unicodedata import name

from boards import views
from django.contrib import admin

urlpatterns = [
    path('boards/', views.boards, name='boards'),
    path('new_board/', views.new_board, name='new_board'),
    path('new_post/<int:topic_id>', views.new_post, name='new_post'),
    path('boards/<int:board_id>/', views.board_topics, name='board_topics'),
    path('boards/<int:board_id>/topics/<int:topic_id>', views.topic_posts, name='topic_posts'),
    path('boards/<int:board_id>/new/', views.new_topic, name='new_topic'),
    path('boards/<int:board_id>/topics/<int:topic_id>/posts/<int:post_id>/edit/', views.PostUpdateView.as_view(),
         name='edit_post'),

]
    # path('login/', views.login, name='login'),
    # path('logout/', views.logout_user, name='logout'),

#path('boards/<int:board_id>/new/', views.new_topic, name='new_topic')
#    path('boards/<int:board_id>/new/', views.new_topic, name='new_topic')

