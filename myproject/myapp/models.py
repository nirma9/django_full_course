from django.db import models 
class student(models.Model):
               name = models.CharField(max_length=100)
               roll_no = models.IntegerField()
               grade = models.CharField(max_length=10)
                
               def __str__(self):
                       return f"{self.name} - {self.roll_no}"
               
s = student(name = "nirma",roll_no=101,grade="A")

               
               
                   
               
                  