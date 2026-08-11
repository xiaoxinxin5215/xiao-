from django.contrib import admin

# Register your models here.
'''从这里开始注册:'''
#注册Topic :
from.models import Topic  #先导入要注册的模型         
admin.site.register(Topic)#让Django通过管理网站管理模型


#注册Entry模型:
from.models import Entry  #先导入要注册的模型
admin.site.register(Entry)#让Django通过管理网站管理模型


