from django.db import models

category_choices =[
    ('veg','veg'),
    ('Non-Veg','Non-Veg'),
    ('Desserts','Desserts'),
    ('Drinks','Drinks'),
    ('Beverages','Beverages'),
    ('Fast Food','Fast Food'),
    ('Tiffins','Tiffins')
]
class Food(models.Model):
    img = models.ImageField(upload_to='foods/')
    name = models.CharField(max_length=30)
    price = models.FloatField()
    category = models.CharField(max_length=20,choices=category_choices,blank=False,null=False,default="veg")
    is_prepared = models.BooleanField(default=True)
    description = models.TextField()