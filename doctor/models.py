from django.db import models

# Create your models here.
class Hospitals(models.Model):
    reg_no = models.IntegerField()
    name = models.CharField(max_length=100)
    location = models.TextField()
    phone = models.IntegerField()
    bed_count = models.IntegerField()

    def __str__(self):
        return f"{self.reg_no} - {self.name}"

class Doctors(models.Model):
    # Cardiology, Neurology, gastroenterology, Endocrinologist,
    SPECI_FIELDS = [
        ('Cardiology','Cardiology'),
        ('Neurology','Neurology'),
        ('Gastroenterology','Gastroenterology'),
        ('Endocrinologist','Endocrinologist'),
    ]
    hospital = models.ForeignKey(Hospitals,on_delete=models.CASCADE,related_name='doctors')
    name =  models.CharField(max_length=100)
    joining_date = models.DateField()
    specialization = models.CharField(max_length=100,choices = SPECI_FIELDS)
    salary = models.IntegerField()
    days_of_weeks = models.IntegerField()

    def __str__(self):
        return f"{self.specialization} - {self.name}"
