from faker import Faker

import os
from random import *
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ormpro.settings')
django.setup()
from ormapp.models import Employee
# os.environ.setdefault('DJANGO_SETTINGS_MODULE','ormpro.settings')
# django.setup()
# def phonenum():
#     d1=randint(6,9)
#     num=''+str(d1)
#     for i in range(9):
#         num+=str(randint(0,9))
#     return int(num)

def populate(n):
    for i in range(n):
        fake = Faker()
        fname=fake.name()
        fage=fake.random_int(min=10,max=50)
        fsal=fake.random_int(min=19000,max=50000)
        fadd=fake.address()
        fdept = fake.random_element(['HR', 'IT', 'Sales', 'Marketing', 'Finance', 'Admin'])
        # femail=fake.email()
        Employee.objects.get_or_create(name=fname,age=fage,sal=fsal,dept=fdept,add=fadd)
        
num=eval(input('Enter the number of Records you want to insert: '))
populate(num)
print(f'{num} records Successfully inserted')
