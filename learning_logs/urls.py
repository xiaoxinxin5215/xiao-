'''定义leanrning_logs应用程序的URL模式'''
from django.urls import path
from . import views  #导入当前目录下的views.py文件

from django.conf import settings
from django.conf.urls.static import static


app_name = 'learning_logs'  #指定这个URL模式所属的应用程序,这样在其他地方引用这个URL模式时就可以使用这个名字来区分不同的应用程序
urlpatterns = [
   #主页
    path('',views.index,name='index'),  #在这个列表里添加一个URL模式来指向视图函数index,当用户访问http://localhost:8000/时Django就会调用这个函数
    path('topics/',views.topics,name='topics'),#我们又添加了一个path,目的:显示所有主题的页面

    #添加特定主题的URL模式:
    path('topics/<int:topic_id>/',views.topic,name='topic'),
    
      #用于用户自行能够添加的新主题的网页:
    path('new_topic/',views.new_topic,name='new_topic'),

    #用于用户能自主添加新条目的页面:
    path('new_entry/<int:topic_id>/',views.new_entry,name='new_entry'),  #这个URL其中的id是一个与主题ID匹配的数,代码<int:topic_id>捕获了一个数值并赋给变量topic_id
                                                      #当请求的URL与这个模式匹配时,Django会将请求和主题ID发给函数new_entry()
    #用于用户能够编辑条目的页面:
    path('edit_entry/<int:entry_id>/',views.edit_entry,name='edit_entry'),  #代码<int:entry_id>捕获了一个数值并赋给变量entry_id,当请求的URL与这个模式匹配时会将请求
                                                                          #发给视图函数edit_entry()

                                                                        
    
         ] 
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)