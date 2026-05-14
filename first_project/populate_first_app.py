import os
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'first_project.settings')   

import django
django.setup()
from faker import Faker

from first_app.models import Topic, Webpage, AccessRecord

fake = Faker()

topics = ['Search', 'Social', 'Marketplace', 'News', 'Games', 'Education','Finance']

def add_topic():
    t = Topic.objects.get_or_create(top_name = random.choice(topics))[0]
    t.save()
    return t    

def populate(n = 20):
    for entry in range(n):
        
        top = add_topic()
        
        fake_url = fake.url()
        fake_name = fake.company()
        fake_date = fake.date()   
        
        Webpage.objects.get_or_create(topic = top, url = fake_url, name = fake_name)[0]
        
        acc_rec = AccessRecord.objects.get_or_create(name = Webpage.objects.get(name = fake_name), date = fake_date)[0]
 
if __name__ == '__main__':
    print('Populating the databases...Please Wait')
    populate(20)
    print('Populating Complete')       
          
