from django.shortcuts import render,redirect
from django.views.generic import ListView,DetailView
from django.views.generic.edit import DeleteView,UpdateView
from django.views.generic.edit import CreateView
from django.contrib.auth.hashers import make_password
from django.contrib.auth.hashers import check_password
from.models import story,readers
from.forms import ReaderForm
from django.urls import reverse_lazy
# Create your views here.
def signup(request):
    if request.method == "POST":
        form=ReaderForm(request.POST)
        if form.is_valid():
            reader=form.save(commit=False)
            reader.password=make_password(form.cleaned_data['password'])
            reader.save()
            return redirect("all-stories")
    else:
        form=ReaderForm()
    return render(request,'Stories/signup.html',
                  {'form':form}
                  )
def login_view(request):
    if request.method=="POST":
        email=request.POST.get("email")
        password=request.POST.get("password")

        try:
            reader=readers.objects.get(email=email)
            if check_password(password,reader.password):
                request.session["reader_id"]=reader.id
                return redirect("all-stories")
            else:
                error= "Invalid Password"
        except readers.DoesNotExist:
            error="Email not found"
        return render(request,"Stories/login.html",{"error":error})
    return render(request,"Stories/login.html")

def logoutview(request):
    request.session.flush()
    return redirect("login")

class StoryUpdateView(UpdateView):
    model=story
    fields=["title","content","image"]
    template_name="Stories/edit_story.html"

    def dispatch(self, request, *args, **kwargs):
        story_obj=self.get_object()
        if story_obj.author.id != request.session.get("reader_id"):
            return redirect("all-stories")
        return super().dispatch(request, *args, **kwargs)
    def get_success_url(self):
        return reverse_lazy("all_stories")
    
class StoryDeleteView(DeleteView):
    model=story
    template_name="Stories/confirm_delete.html"
    success_url=reverse_lazy("all_stories")

    def dispatch(self, request, *args, **kwargs):
        story_obj=self.get_object()
        if story_obj.author.id != request.session.get("redaer_id"):
            return redirect("all-stories")
        return super().dispatch(request, *args, **kwargs)
    

class indexViewClass(ListView):
     template_name="Stories/index.html"
     model=story
     ordering=["-date_upload"]
     context_object_name="stories"

     def get_queryset(self):
         query_set=super().get_queryset()
         data=query_set[:3]
         return data



class storyView(ListView):
    template_name="Stories/all_stories.html"
    model=story
    context_object_name="stories"

    def dispatch(self, request, *args, **kwargs):
        if not request.session.get("reader_id"):
            return redirect("login")
        return super().dispatch(request, *args, **kwargs)
class DetailStoryView(DetailView):
    template_name= "Stories/detail_story.html"
    model=story
    context_object_name="astory"