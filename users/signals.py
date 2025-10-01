from django.db.models.signals import post_save, post_migrate
from django.contrib.auth.models import Group, Permission
from django.dispatch import receiver
from .models import CustomUser

@receiver(post_migrate)
def create_default_groups(sender, **kwargs):

    roles = ["manager", "supervisor", "staff", "client"]
    for role in roles:
        Group.objects.get_or_create(name=role)
    
    # Manager Group
    manager_group = Group.objects.get(name="manager")
    perms = Permission.objects.filter(
        codename__in=[
            "add_user", "change_user", "delete_user" , "view_user", 
            "add_blog", "change_blog", "delete_blog", "view_blog"
        ]
    )
    manager_group.permissions.set(perms)
    
    # Supervisor Group
    supervisor_group = Group.objects.get(name="supervisor")
    perms = Permission.objects.filter(
        codename__in=[
            "add_user", "change_user", "view_user", 
            "add_blog", "change_blog", "view_blog"
        ]
    )
    supervisor_group.permissions.set(perms)
    
    # Staff Group
    staff_group = Group.objects.get(name="staff")
    staff_group.permissions.clear()
    
    # Client Group
    client_group = Group.objects.get(name="client")
    client_group.permissions.clear()
        
@receiver(post_save, sender=CustomUser)
def async_role_and_group(sender, instance, **kwargs):
    if instance.role:
        try:
            group = Group.objects.get(name=instance.role)
            instance.groups.clear()
            instance.groups.add(group)
        except Group.DoesNotExist:
            pass