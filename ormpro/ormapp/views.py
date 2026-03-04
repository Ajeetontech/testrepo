from django.shortcuts import render
from ormapp.models import Employee
# Create your views here.
from django.db.models import Q
def Extracting_views(request):
    # data=Employee.objects.filter(age__gte=19)
    # data=Employee.objects.filter(name__startswith='a')
    # data=Employee.objects.filter(name__contains='allen')
    # data=Employee.objects.exclude(sal__range=[25000,35000] )
    # data=Employee.objects.filter(~Q(sal__range=[25000,35000]) )
    # data=Employee.objects.filter(age__in=[10,11,14])
    # data=Employee.objects.filter(Q(name__startswith='A') | Q(sal__gt=35000) )
    # data=Employee.objects.values_list('name','age')
    # data=Employee.objects.values('name','age')
    # data=Employee.objects.only('name','age')
    # print(data)
    # return render(request,'home.html',{'data':data})
    
    #AGGREGATE
    from django.db.models import Avg,Min
    # avg=Employee.objects.all().aggregate(Avg('sal'))
    avg=Employee.objects.all().aggregate(Min('sal'))
    return render(request,'agg.html',{'min':avg['sal__min']})