from.import views
from django.urls import path

urlpatterns = [
    path("",views.indexViewClass.as_view(),name="home"),
    path("signup/",views.signup,name="new_user"),
    path("login/",views.login_view,name="login"),
    path("logout/",views.logoutview,name="logout"),
    path("AllStories/",views.storyView.as_view(),name="all-stories"),
    path("story/<int:pk>/edit/",views.StoryUpdateView.as_view(),name="edit-story"),
    path("story/<int:pk>/delete/",views.StoryDeleteView.as_view(),name="delete-story"),
    path("<slug:slug>/",views.DetailStoryView.as_view(),name="detail_story")
]
