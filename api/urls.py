from django.urls import path
from home.views import index, human, ClassHuman

urlpatterns =[
    path('index/',index,name='index'),
    path('human/',human,name='human'),
    path('classHuman/',ClassHuman.as_view(), name='classHuman')
]