import threading
import time
from django.http import HttpResponse
from django.db import transaction
from .models import TestModel
from .rectangle import Rectangle

# Create your views here.

def question1(request):

    start_time = time.time()
    TestModel.objects.create(name="Signal Test")
    end_time = time.time()
    print(f"Request Time: {end_time - start_time}")
    return HttpResponse("Signal Test Complete")

def question2(request):

    print("View Thred ID:", threading.get_ident())
    TestModel.objects.create(name="Thread Test")
    return HttpResponse("Thread Test Complete")

def question3(request):

    before_count = TestModel.objects.count()
    print("Records before transaction :", before_count)
    
    try:
        with transaction.atomic():
            TestModel.objects.create(name="Transaction Test")
            raise Exception("Rollback")
    
    except Exception as e:
        print(e)
    
    after_count = TestModel.objects.count()

    print("Records after rollback", after_count)

    return HttpResponse(f"Records after rollback: {after_count}")

def rectangle_test(request):

    rectangle = Rectangle(10, 5)

    dimensions = []

    for value in rectangle:
        dimensions.append(str(value))

    return HttpResponse(f"Rectangle Dimensions: {', '.join(dimensions)}")