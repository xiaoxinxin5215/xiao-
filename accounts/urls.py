'''为应用程序accounts定义URL模式'''

from django.urls import path,include#在这里我们导入了path函数和include函数以便能够包含Django定义的一些默认的身份验证URL

from . import views#因为在accounts中所以我们可以从那里导入views模块




app_name='accounts' #这里变量app_name的值设置成了'accounts',让Django能够将这些URL与其他应用程序的URL区分开来

urlpatterns=[
  #包含默认的身份验证URL
  path('',include('django.contrib.auth.urls')),
  #注册页面
  path('register/', views.register,name='register'),

]