from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Topic(models.Model):              #创建一个叫Topic用来继承Model的(Model:Django中定义了模型基本功能的类)
   #  用户学习主题                       这里表明此类的功能是帮助用户有更好的体验,所以创建很多个主题          
   text=models.CharField(max_length=200)                 #属性text是一个CharFiel即字符字段,在这里调用models.CharField方法
                                                                                  #来指定参数max_length是用来告诉Django该数据库中预留了多少空间                                                                                   
   date_added=models.DateTimeField(auto_now_add=True)                      #属性 date_added用来记录日期和时间的数据,在这里我们传递了实参auto_now_add将它的布尔值设成了True
                                                                                  #来表明每当用户创建新主题时,Django到要将这个属性自动设置为当前的日期和时

   #在此模型添加字段owner,它会建立到模型User的外键关系,当用户被删除时,所有与之相关联的主题也会被删除:
   owner=models.ForeignKey(User,on_delete=models.CASCADE)


   def _str_(self):                #创建一个新是方法来让Django每当要生成模型的输出时都应该返回属性text的值
         #返回模型的字符串表示
         return self.text
   

'''添加一个新类:'''
class Entry(models.Model):
#学到的有关某个主题的具体知识
       topic=models.ForeignKey(Topic,on_delete=models.CASCADE)
       text=models.TextField()
       date_added=models.DateTimeField(auto_now_add=True)

      #新增图片上传字段，blank、null=True代表图片可选上传
       image = models.ImageField(upload_to="entry_images",blank=True,null=True)
     

       #现在我们又要在这嵌套一个类:
       class  Meta:
          verbose_name_plural='entries'
      #注意这里的函数与刚刚嵌套的类同级不在里面:
       def _str_(self):
      #返回一个表示条目的简单字符串
         return f"{self.text[:50]}..."
