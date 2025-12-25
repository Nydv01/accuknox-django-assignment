import time
import threading
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import TestModel

@receiver(post_save, sender=TestModel)
def signal_demo(sender, instance, **kwargs):
    print("Signal Thread ID:", threading.get_ident())
    print("Signal started")
    time.sleep(2)
    print("Signal finished")
    raise Exception("Force rollback from signal")
