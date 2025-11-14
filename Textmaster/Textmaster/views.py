from django.shortcuts import render

def index(request):
    return render(request,'index.html')

def analyze(request):
    text1=request.GET.get('text1')
    upper=request.GET.get('upper','off')
    capitalize=request.GET.get('capitalize','off')
    title=request.GET.get('title','off')
    isalpha=request.GET.get('isalpha','off')
    isalnum=request.GET.get('isalnum','off')
    isdigit=request.GET.get('isdigit','off')
    isdecimal=request.GET.get('isdecimal','off')
    islower=request.GET.get('islower','off')
    lower=request.GET.get('lower','off')
    isspace=request.GET.get('isspace','off')



    if upper == 'on':
        analyzed_text=text1.upper()
        mess="Converted to Uppercase"
    elif lower == 'on':
        analyzed_text=text1.lower()
        mess = "Converted to Lowercase"
    elif capitalize == 'on':
        analyzed_text=text1.capitalize()
        mess = "Capitalized Text"
    elif title == 'on':
        analyzed_text=text1.title()
        mess = "Title Case Applied"
    elif isalpha == 'on':
        analyzed_text=text1.isalpha()
        mess = "Is Alpha Check"
    elif isalnum == 'on':
        analyzed_text=text1.isalnum()
        mess = "Is Alphanumeric Check"
    elif isdigit == 'on':
        paranalyzed_textmes=text1.isdigit()
        mess = "Is Digit Check"
    elif isdecimal == 'on':
        analyzed_text=text1.isdecimal()
        mess = "Is Decimal Check"
    elif islower == 'on':
        analyzed_text=text1.islower()
        mess = "Is Lowercase Check"
    elif isspace == 'on':
        analyzed_text=text1.isspace()
        mess = "Is Space Check"
    else:
        analyzed_text = text1
        mess="No option selected"

    parmes={'original':text1,'result':analyzed_text,'message':mess} 

    return render(request,'analyze.html',parmes)