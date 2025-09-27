from django.db import models

# Create your models here.

class SampleTable(models.Model):
    id = models.AutoField(primary_key=True)
    user_name = models.CharField(max_length=50)
    user_email = models.CharField( max_length=254)

    def __str__(self):
        return self.user_name 


class DressCtegory(models.Model):
    category_name =  models.CharField(max_length=50)


    def __str__(self):
        return self.category_name


class DressDetailsTable(models.Model):
    id = models.AutoField(primary_key=True)
    dress_name = models.CharField(max_length=100)
    dress_image = models.URLField( max_length=1000)
    dress_price = models.IntegerField()
    dress_ctegory = models.ForeignKey("DressCtegory" , on_delete=models.CASCADE, default="")


    def __str__(self):
        return self.dress_name
    
    

    
    
    
