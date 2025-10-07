from django.db import models
from django.utils import timezone


class Teacher(models.Model):
    name=models.CharField(max_length=100)
    reg_no=models.CharField(max_length=100)
    phone_number=models.CharField(max_length=12)
    
    def __str__(self):
        return self.name
    
    
class Add_student(models.Model):
    name=models.CharField(max_length=100)
    clas=models.CharField(max_length=10)
    reg=models.CharField(max_length=20)
    phone=models.CharField(max_length=20)
    img=models.ImageField(upload_to='img/',blank=True,null=True)
    
    def __str__(self):
        return f'{self.name}-Class {self.clas}'
    
    
class Result(models.Model):
    student=models.ForeignKey(Add_student,on_delete=models.CASCADE)
    name=models.CharField(max_length=50)
    clas=models.CharField(max_length=10)
    subject=models.CharField(max_length=20)
    mark=models.CharField(max_length=10)
    exm_num=models.CharField(max_length=10)
    exm_date=models.DateTimeField(default=timezone.now)
    
    
    def __str__(self):
        return f'{self.student.name}-{self.subject}'
    
    
    
    
    
class Add_money(models.Model):
    student=models.ForeignKey(Add_student,on_delete=models.CASCADE)
    amount=models.CharField(max_length=10)
    date=models.DateTimeField(default=timezone.now)

    def __str__(self):
        return  f'{self.student.name}-{self.student.clas}'  
    
    