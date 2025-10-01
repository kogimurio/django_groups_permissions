from django.shortcuts import render
from django.contrib.auth.decorators import login_required, user_passes_test


def homepage_view(req):
    return render(req, 'blog/home.html')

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

