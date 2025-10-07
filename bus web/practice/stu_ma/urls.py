
from django.urls import path,include


from . import views


urlpatterns = [
   
   path('',views.home,name='home'),
   path('teacher/<int:user_id>',views.teacher,name='teacher'),
   path('stu_add/',views.student_add,name='student_add'),
   path('stu_result/',views.result_add,name='result_add'),
   path('stu_money/',views.money_add,name='money_add'),
   path('student_login/',views.student_login,name='student_login'),
   path('student_profile/<int:user_id>',views.student_profile,name='student_profile'),
   
]