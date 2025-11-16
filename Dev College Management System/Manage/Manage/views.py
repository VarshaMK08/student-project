from django.shortcuts import render
from django.http import JsonResponse

from collegedb.models import Student
from collegedb.models import Professor
from eventdb.models import Events
from eventdb.models import Hosts
from eventdb.models import EventHost
from eventdb.models import Registration


api_key = "AIzaSyCuYo0JRPHhr_lT7aVWyppYhK61YSG7UUs"

def chatbox(request):
    query = request.GET.get("query")

    # If no query, just load the HTML page
    if request.method == "GET" and query is None:
        return render(request, "chatbox.html")

    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"

    payload = {
        "contents": [
            {
                "parts": [
                    {"text": query}
                ]
            }
        ]
    }

    params = {"key": api_key}

    response = request.post(url, params=params, json=payload)
    data = response.json()

    try:
        text_output = data["candidates"][0]["content"]["parts"][0]["text"]
    except:
        text_output = "Sorry, I could not process that."

    return JsonResponse({
        "output": text_output
    })

def fetch_events(request):
    #this return all the events
    result = list(Events.objects.values())  

    #filter by fields
    #result = list(Events.objects.filter(name='nie fest').values())

    #relational querying
    #result = list(Events.objects.filter(price__lte = 1000).values())

    #gte = greater than or equal to
    #lt = lower than

    #Join Operation
    #result = list(Events.objects.filter(event_id = 1).values())

    #    return JsonResponse(result, safe=False)
    return render(request, 'events.html',context={'events':result})

def add_event(request):
    name_value = request.GET.get('name')
    price_value = request.GET.get('price')
    limit_value = request.GET.get('limit')
    desc_value = request.GET.get('desc')

    Events.objects.create(
        name = name_value,
        price = price_value,
        limit=limit_value,
        desc=desc_value
    )
    return JsonResponse({'message':'Event Added'})

def update_host(request):
    event_id_value = request.GET.get('event_id')
    host_id_value = request.GET.get('host_id')

    event = Events.objects.get(event_id=event_id_value)
    host = Hosts.objects.get(host_id=host_id_value)  

    EventHost.objects.create(
        event_id=event,
        host_id=host
    )

    return JsonResponse({'message': 'Event Host Updated'})
    
def update_event(request):
    name_value = request.GET.get('name')
    price_value = request.GET.get('price')
    limit_value = request.GET.get('limit')
    desc_value = request.GET.get('desc') 

    event = Events.objects.get(name=name_value)
    event.price=price_value
    event.desc=desc_value
    event.limit=limit_value

    event.save()
    return JsonResponse({'message':'Event Updated'})

def delete_event(request):
    name_value = request.GET.get('name')

    event = Events.objects.get(name=name_value)

    event.delete()
    return JsonResponse({'message':'Event Deleted'})

def fetch_hosts(request):
    result = list(Hosts.objects.values())
    return JsonResponse(result,safe=False)

def add_host(request):
    name_value = request.GET.get('name')
    place = request.GET.get('place')
    host_id = request.GET.get('host_id')
    image = request.GET.get('image')

    Hosts.objects.create(
        name = name_value,
        place = place,
        host_id=host_id,
        image=image
    )
    return JsonResponse({'message':'Host Added'})



def update_add_host(request):
    name_value = request.GET.get('name')
    place = request.GET.get('place')
    host_id = request.GET.get('host_id')
    image = request.GET.get('image') 

    event = Hosts.objects.get(name=name_value)
    event.place=place
    event.host_id=host_id
    event.image=image

    event.save()
    return JsonResponse({'message':'Host Updated'})


def fetch_eventHost(request):
    result = list(EventHost.objects.values())
    return JsonResponse(result,safe=False)

def fetch_registration(request):
    result = list(Registration.objects.values())
    return JsonResponse(result,safe=False)


students=[
    {
        'id':1,
        'name':'Varsha',
        'age':19,
        'usn':45
    },
    {
        'id':2,
        'name':'Vibha',
        'age':17,
        'usn':12
    }    

]
def view_student(request):
    students = Student.objects.all().values('name', 'age','usn')
    return JsonResponse(list(students), safe=False)

def add_student(request):
    # name=request.GET.get('name')
    # age=request.GET.get('age')
    # course=request.GET.get('course') 
    
    name=request.POST.get('name')
    age=request.POST.get('age')
    usn=request.POST.get('usn')

    new_id = len(students)+1
    new_student = {'id':new_id,'name':name,'age':int(age),'usn':usn}
    students.append(new_student)
    
    return JsonResponse({'students':new_student})


professors=[
    {
        'id':1,
        'name':'Abc',
        'age':37,
        'subject':'Java'
    },
    {
        'id':2,
        'name':'Xyz',
        'age':47,
        'subject':'Python'
    }    

]
def view_professor(request):
    professors = Professor.objects.all().values('name', 'age','id')
    return JsonResponse(list(professors), safe=False)

def add_professor(request):
    name=request.GET.get('name')
    age=request.GET.get('age')
    subject=request.GET.get('subject')

    if not all([name,age,subject]):
        return JsonResponse({'error':'please provide name,age and subject'},status=400)
    
    new_id = len(professors)+1
    new_professor = {'id':new_id,'name':name,'age':int(age),'subject':subject}
    professors.append(new_professor)
    
    return JsonResponse({'professor':new_professor})


facilities=[
    {
        'id':1,
        'name':'Library',
        'status':'Available'
    },
    {
        'id':2,
        'name':'Lab',
        'status':'Maintained'
    }    

]
def view_facility(request):
    return JsonResponse({'Facilities':facilities})

def add_facility(request):
    name=request.GET.get('name')
    status=request.GET.get('status')

    if not all([name,status]):
        return JsonResponse({'error':'please provide name,status'},status=400)
    
    new_id = len(facilities)+1
    new_facility = {'id':new_id,'name':name,'status':status}
    facilities.append(new_facility)
    
    return JsonResponse({'facilites':new_facility})