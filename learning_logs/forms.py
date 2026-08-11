from django import forms
from .models import Topic #还导入了Topic模型

from .models import Entry


class TopicForm(forms.ModelForm): #定义了一个名为TopicForm的类,它呀!继承了forms.ModelForm
    class Meta: #这是最简单的ModelForm版本只包含一个内嵌的Meta类,告诉Django根据那个模型创建表单以及在表单中包含哪些字段
       model=Topic #这里指定根据模型Topic创建表单
       fields=['text']  #其中包含字段text
       labels={'text':''} #字典labels中的空字符串告诉Django不要为字段text生成标签

class EntryForm(forms.ModelForm):              #这个类同样也继承了forms.ModelForm
    class Meta:                          #在此包含Meta类来指出表单基于哪个模型以及要在表单中包含哪些字段
        model=Entry
        fields={'text',"image"}
        labels={"text":" "}                      #在此给text指定了一个空白标签
        widgets={"text":forms.Textarea(attrs={'cols':80})}  #在此的widgets(小部件)属性是一种HTML表单元素如文本框,多行文本区域或下拉列表等通过设置此属性可覆盖Django选择的默认小部件
                                                                       #这里具体是让Django使用宽度为80列(默认是40列)的forms.Textarea元素




