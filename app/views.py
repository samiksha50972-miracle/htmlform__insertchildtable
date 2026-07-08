from django.shortcuts import render
from django.http import HttpResponse
from app.models import *
# Create your views here.
def insertintotopic(request):
    if request.method=='POST':
        topic=request.POST['tname']
        TO=Topic.objects.get_or_create(topic_name=topic)
        if TO[1]:
            return HttpResponse('topic object created')
        return HttpResponse('topic object present')
    return render(request,'insertintotopic.html')




def insertintowebpage(request):
    if request.method=='POST':
        topicname=request.POST['topicname']
        name=request.POST['name']
        url=request.POST['url']
        email=request.POST['email']
        TO=Topic.objects.get(topic_name=topicname)    
        WO=Webpage.objects.get_or_create(topic_name=TO,name=name,email=email,url=url)
        if WO[1]:
            return HttpResponse('web oage pbj crwated')
        return HttpResponse('web ibj presnt')


    ATO=Topic.objects.all()
    d={'ATO':ATO}
    return render(request,'insertintowebpage.html',d)



def select_multiple(request):
    if request.method=='POST':
        ltn=request.POST.getlist('tn')
        print(ltn)
        ELQS=Webpage.objects.none()  #empty query-set 
        for topic in ltn:
            ELQS=ELQS | Webpage.objects.filter(topic_name=topic)
        D1={'ELQS':ELQS}
        print(D1)
        return render(request,'displaywebpage.html',D1)



    ato=Topic.objects.all()
    d={'ato':ato}
    return render(request,'select_multiple.html',d)



def selectwebpage(request):
    if request.method=='POST':
        webpagelist=request.POST.getlist('webpage')
        print(webpagelist)
        EQS=AccessRecords.objects.none()
        for webpage in webpagelist:
            AO=AccessRecords.objects.filter(name=webpage)
            EQS=EQS | AO
        print(EQS)
        return render(request,'displayaccess.html',{'EQS':EQS})

    AWO=Webpage.objects.all()
    return render(request,'selectwebpage.html' ,{'AWO':AWO})


def insertintoaccess(request):
    if  request.method=='POST':
        webpage=request.POST.get('name')
        author=request.POST.get('author')
        WO=Webpage.objects.get(id=webpage)
        date=request.POST.get('date')
        TAO=AccessRecords.objects.get_or_create(name=WO,author=author,date=date)
        if TAO[1]:
            return HttpResponse('Access obj created')
        else:
            return HttpResponse('Access obj present')
    AWO=Webpage.objects.all()
    return render(request,'insertintoaccess.html',{'AWO':AWO})
