from django.shortcuts import render,get_object_or_404,redirect
from . models import Teacher,Add_student,Result,Add_money
from django.contrib import messages




def home(request):
    if request.method == 'POST':
        phone=request.POST.get('phone')
        reg=request.POST.get('reg_no')
        
        try:
            user=Teacher.objects.get(phone_number=phone,reg_no=reg)
            request.session['user_id']=user.id
            return redirect('teacher',user.id)
        except Teacher.DoesNotExist:
            return render(request,'home.html',{'error':"Phone nummber or reg no is invalid"})
        

    return render(request,'home.html')


def teacher(request,user_id):
    logged_id = request.session.get('user_id')
    if not logged_id:
        return redirect('login')  # login লাগবে

    if int(logged_id) != int(user_id):
        # চাইলে 403 বা অন্য পেজ দেখাতে পারো
        return render(request, 'forbidden.html', status=403)
    
    user=get_object_or_404(Teacher,id=user_id)
    return render(request,'teacher.html',{'user':user})




def student_add(request):
    if request.method == 'POST':
        
        name=request.POST.get('name')
        clas=request.POST.get('class')
        reg=request.POST.get('reg')
        phone=request.POST.get('phone')
        img=request.FILES.get('img')
        
        Add_student.objects.create(
            name=name,
            clas=clas,
            reg=reg,
            phone=phone,
            img=img,
        )
        
        
    return render(request,'add_student.html')



def result_add(request):
    
    if request.method == 'POST':
        name=request.POST.get('name')
        clas=request.POST.get('class')
        subject=request.POST.get('subject')
        mark=request.POST.get('mark')
        exm_num=request.POST.get('exm_num')
        
        
        try:
            user=Add_student.objects.get(name=name,clas=clas)
        except Add_student.DoesNotExist:
            return render(request,'add_result.html',{'error':"Name or class is wrong"})
        
        
        
        
        Result.objects.create(
            student=user,
            name=name,
            clas=clas,
            subject=subject,
            mark=mark,
            exm_num=exm_num
        )
        
    return render(request,'add_result.html')
    
 
 
def  money_add(request):
    if request.method == "POST":
        name=request.POST.get('name')
        clas=request.POST.get('class')
        amount=request.POST.get('amount')
        
        try:
            student=Add_student.objects.get(name=name,clas=clas)
        except Add_student.DoesNotExist:
            return render(request,'add_money.html',{'error':'Name or class is wrong'})
        
        Add_money.objects.create(
            student=student,
            amount=amount,
            
        )
        messages.success(request, "Form submitted successfully ✅")
        return redirect("money_add")  
        
    return render(request,'add_money.html')






def student_login(request):
        if request.method == 'POST':
            phone=request.POST.get('phone')
            reg=request.POST.get('reg_no')
        
            try:
                user=Add_student.objects.get(phone=phone,reg=reg)
                request.session['user_id']=user.id
                return redirect('student_profile',user.id)
            except Add_student.DoesNotExist:
                return render(request,'student_login.html',{'error':"Phone nummber or reg no is invalid"})
            
            
        return render(request,'student_login.html')
 

    
def student_profile(request,user_id):
    logged_id = request.session.get('user_id')
    if not logged_id:
        return redirect('login')  # login লাগবে

    if int(logged_id) != int(user_id):
        # চাইলে 403 বা অন্য পেজ দেখাতে পারো
        return render(request, 'forbidden.html', status=403)
    
    user=get_object_or_404(Add_student,id=user_id)
    results=Result.objects.filter(student=user)
    money=Add_money.objects.filter(student=user)
    return render(request,'student_profile.html',{'user':user,'results':results,'money':money})    
    