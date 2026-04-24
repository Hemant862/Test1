from django.db.models.signals import post_save
from . models import User
from  django.dispatch import receiver
from django.core.mail import send_mail


@receiver(post_save,sender=User)
def send_welcome_mail(sender,instance,created,**kwargs):
    if created:
        print(instance.email,instance.username)
        subject='Welcome to Our Platform'
        message=f' Hello {instance.username}  \n  Your account has been created successfully!'
        from_email='yog.esh.6g1a9@gmail.com'
        recipient_list=[instance.email]

        send_mail(subject,message,from_email,recipient_list)