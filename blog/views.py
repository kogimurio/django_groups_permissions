from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test, permission_required
from .models import blog


def homepage_view(req):
    blogs = blog.objects.all()
    return render(req, 'blog/home.html', {"blogs": blogs})

def is_manager(user):
    return user.groups.filter(name="manager").exists()

def is_supervisor(user):
    return user.groups.filter(name="supervisor")


def is_manager_or_is_supervisor(user):
    return user.groups.filter(name__in=['manager', 'supervisor']).exists()


@login_required(login_url='login')
@user_passes_test(is_manager, login_url='login')
def manage_view(req):
    return render(req, 'blog/manager.html')


@login_required(login_url='login')
@user_passes_test(is_manager_or_is_supervisor, login_url='login')
def supervisor_view(req):
    return render(req, 'blog/supervisor.html')


@permission_required('blog.change_blog', login_url='login')
def blog_edit_view(req, id):
    blog_post = get_object_or_404(blog, id=id)
    
    if req.method == "POST":
        blog_post.title = req.POST.get('title')
        blog_post.content = req.POST.get('content')
        blog_post.save()
        return redirect('/')
    return render(req, 'blog/edit.html', {'blog_post': blog_post})


@permission_required('blog.delete_blog', login_url='login')
def blog_delete(req, id):
    blog_post = get_object_or_404(blog, id=id)
    blog_post.delete()
    return redirect('/')
