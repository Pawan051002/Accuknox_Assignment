import threading
import time
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import TestModel

@receiver(post_save, sender=TestModel)
def signal_receiver(sender, instance, **kwargs):

    if instance.name == "Signal Test":
        print("Signal Started")
        time.sleep(5)
        print("Signal Finished")
    
    elif instance.name == "Thread Test":
        print("Signal Thread ID:", threading.get_ident())

    elif instance.name == "Transaction Test":
        count = TestModel.objects.count()
        print("Records:", count)