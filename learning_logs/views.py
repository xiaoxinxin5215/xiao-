from django.shortcuts import render,redirect
from .models import Topic
from .models import Entry
from .forms import TopicForm

from .forms import EntryForm      

from django.contrib.auth.decorators import login_required

from django.http import Http404 




# Create your views here.

#在此创建视图:
def index(request):  #定义一个叫index的函数来处理主页的请求,这个函数接受一个参数request,它包含了用户请求的所有信息,这个函数的作用是告诉Django当用户访问主页时应该显示什么内容了
    #学习笔记主页
    return render(request,'learning_logs/index.html') #render()函数接受一个HTTP请求和一个模板的名称,并返回一个HTTP响应,这个响应包含了使用给定的模板渲染的内容,
                                        #在这里我们告诉Django使用learning_logs/index.html这个模板来生成主页的内容,当用户访问主页时,Django就会调用这个函数,并返回一个包含主页内容的HTTP响应


@login_required #在函数topics前使用login_required函数充当装饰器@login_required(用@连接),检查用户是否已经登录
def topics(request):  #在此处新添加一个函数:它包含一个形参:Django从服务器那里接收到的request对象
#显示所有主题:
    topics=Topic.objects.filter(owner=request.user).order_by('date_added')     #在这里我们查询了数据库Topic的所有数据,并根据属性date_added进行排序,返回的查询集赋值给了topics
    context={'topics':topics}          #这是一个将发给模版的上下文(上下文:属于一个字典其中的键用于在模版中访问数据的名称而值是要发给模版的数据),这里具体是一组网页中显示的主题
    return render(request,'learning_logs/topics.html',context)  #在创建要使用数据的网页时,在这里调用了render(),并向它传递了request,要使用的模版和字典:context


@login_required
def topic(request,topic_id): #在这里特别说一下形参topic_id这实际上是一个视图函数,接受表达式:/<int:topic_id>/所捕获的值并将其赋给了topic_id
   #显示特定主题及其所有条目
    #获取:
   topic=Topic.objects.get(id=topic_id)       #使用get()来获取指定的主题
    #确认请求的主题是否属于当前用户
   if topic.owner !=request.user:     #在用户请求无权访问的主题时去引发这个异常,所以编写一个if语句,如果请求的主题不归当前请求的这个用户的所有则引发404异常反之不报接下来也不会返回错误页面
       raise Http404                              #但如果引发了异常404后就会返回一个404错误页面



   entries=topic.entry_set.order_by('-date_added')#date_added进行排序,前面的-来表明按降序排序即先显示最近的条目

   context={'topic':topic,'entries':entries}   #我们将主题和条目都储存到字典context中
   return render(request,'learning_logs/topic.html',context)    #最后再调用render()并向它传递request对象,模版(topic.html)及字典(context)  



#补充:
# GET请求:对于只是从服务器读取数据的页面;POST请求:用于在用户通过表单提交信息时通常使用的请求
@login_required
def new_topic(request):           #在这个函数中将请求对象request作为参数,在最初请求时用户方请求该网页时,浏览器将发送某个(比如POST)请求,在用户填写并提交表单时,浏览器将发送某个请求(比如POST)
     '''添加用户能够添加的新主题'''
     if request.method !='POST':    #首先我们使用if测试语句来确定请求方法是GET还是POST
         #未提交数据:创建一个新表单 ,这里以POST为例如果返回的是空表单就说明不用此请求即这里为POST
         form=TopicForm()
     else:                         #否则如果不返回空表单则执行该请求的代码
      #POST提交的数据:对数据进行处理
      form=TopicForm(data=request.POST)      #使用用户输入的数据创建一个TopicForm实例
      if form.is_valid():     #要将用户提交的信息保存到数据库中,必须先通过检测确定它们是有效的才可以,方法is_valid()核实了用户填写了所有必不可少的字段
             new_topic = form.save(commit=False)          #如果所有字段都有效就调用save()方法将表单的数据写入数据库
             new_topic.owner = request.user
             new_topic.save()
             return redirect('learning_logs:topics')    #保存数据后就能离开这个页面啦,为此使用redirect()将用户的浏览器重定向到页面topics
                                                 #现在在页面topics中,用户将在主题页面列表中看到自己输入的主题,函数redirect()的作用:就是将一个视图作为参数,并将用户重定向到与
                                                                                                   #该视图相关联的网页
      #显示空表单或指出表单数据无效:(注意:此部分不包括在任何if测试语句是与它们同级的)
     context={'form':form}            #这里的作用是将我们创建的实例:TopicForm实例通过字典context将表单发给模板
     return render(request,'learning_logs/new_topic.html',context)#在最后让它生成(生成部分:render(request,'learning_logs/new_topic.html',context)一个带表单的网页，
#然后返回给用户看
         



@login_required
def new_entry(request,topic_id):          #在此函数中#在这个函数中将请求对象request作为参数,而包含形参topic_id的目的是用于储存URL中获得的值
    '''在特定主题中让用户能够自主添加新条目'''
    topic=Topic.objects.get(id=topic_id)       #因为在渲染页面和处理表单时,,都需要知道针对的是那个主题,所以要用topic_id来获取正确的主题
                                                                  
    if request.method !='POST':    #这里跟上次一样首先我们使用if测试语句来确定请求方法是GET还是POST
        #未提交数据创建一个空表单, ,这里以POST为例如果返回的是空表单就说明不用此请求即这里为POST
        form=EntryForm()  #使用用户输入的数据创建一个EntryForm()实例
    else: #否则如果不返回空表单则执行该请求(POST)的代码
        #POST提交的数据:对数据进行处理
        form=EntryForm(data=request.POST,files=request.FILES) 
        if form.is_valid():#要将用户提交的信息保存到数据库中,必须先通过检测确定它们是有效的才可以,方法is_valid()核实了用户填写了所有必不可少的字段
            new_entry=form.save(commit=False)          #在调用save时我们还传递了commit参数并其布尔值设置为False,意思是让Django创建一个新的条目,并将其赋值给变量new_entry
                                                                     #但是不保存到数据库
            new_entry.topic=topic     #将属性 new_entry.topic设置为在这个函数最开始从数据库中获取的主题
            new_entry.save() #在此再次调用save,但不给任何参数因为现在的目的就是条目保存到数据库中,并将其与正确的主题相关联
            return redirect('learning_logs:topic',topic_id=topic_id)      #redirect要求提供两个参数:一个是要重定向到的视图,一个是要视图函数提供的参数
                                               #在这里定向到的是topic(),而这个视图函数需要参数topic_id,因此我们设置此参数后并传递给它
    #显示空表单或指出表单数据无效:
    context={'topic':topic,'form':form} #这里的作用是将我们创建的实例:EntryForm实例通过字典context将表单发给模板
    return render(request,'learning_logs/new_entry.html',context)#在最后让它生成(生成部分: render(request,'learning_logs/new_entry.html',context)一个带表单的网页，
#然后返回给用户看
        

@login_required
def edit_entry(request,entry_id):                                           
    '''能够编辑创建后的条目,从而让用户在只想修改一些地方不想重新创建的复杂'''
    entry=Entry.objects.get(id=entry_id)         #获取用户要修改的条目对象以及与其相关联的主题
    topic=entry.topic
    if topic.owner !=request.user:   #首先我们获取指定的条目以及与之相关联的主题,再检查主题的所有者是否属于当前用户的所有如果不是则引发404异常不让其查看相关联的条目,反之正常进行让其
      raise Http404                                                                                                                                        #访问不报404异常


    if request.method !='POST':         #这里与之前不同我们写了当请求方式不为POST时去执行GEF的代码部分时不再去返回空表单
        #初次请求,使用当前的条目填充表单
        form=EntryForm(instance=entry)#当请求方式为GEF将执行这部分的代码意思是使用实参instance创建一个EntryForm实例,在这个表单中使用既有条目对象中的信息填充它,这样用户就能
                                                       #看到既有的数据并能够进行编辑
    else:
        #POST提交的数据,对数据进行处理
        form=EntryForm(instance=entry,data=request.POST,files=request.FILES)     #当请求方式为POST,将传递实参instance=entry和data=request.POST,让Django根据既有条目对象创建一个表单实例
                                                                        #并根据request.POST中的相关信息对其进行修改
        if form.is_valid():#在这里我们检查表单是否有效
            form.save()             #如果有效就调用save()且不指定任何参数,因为此时的条目已经关联到特定的主题啦
            return redirect('learning_logs:topic',topic_id=topic.id)    #这里重定向到显示条目所属主题的页面 
    #显示空表单或指出表单数据无效:
    context={"entry":entry,'topic':topic,'form':form}      
    return render(request,'learning_logs/edit_entry.html',context)#在最后让它生成(生成部分: render(request,'learning_logs/edit_entry.html',context)一个带表单的网页，
#然后返回给用户看
        

