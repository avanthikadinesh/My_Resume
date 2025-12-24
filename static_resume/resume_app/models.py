from django.db import models

# Create your models here.




class Resume(models.Model):
    name = models.CharField(max_length=200)
    age = models.PositiveIntegerField(blank=True, null=True)
    gender = models.CharField(
        max_length=20,
        choices=(('male','Male'), ('female','Female'), ('other','Other')),
        default='other'
    )
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=50, blank=True)
    address = models.TextField(blank=True)
    summary = models.TextField(blank=True)

    def __str__(self):
        return self.name   



class Education(models.Model):
    
    resume = models.ForeignKey('Resume', on_delete=models.CASCADE, related_name='education')
    course = models.CharField(max_length=250)
    institution = models.CharField(max_length=250)
    year = models.CharField(max_length=50, blank=True)
    details = models.TextField(blank=True)

    def __str__(self):
        return f"{self.course} — {self.institution}"


class Project(models.Model):
    resume = models.ForeignKey('Resume', on_delete=models.CASCADE, related_name='projects')
    title = models.CharField(max_length=250)
    description = models.TextField(blank=True)
    link = models.URLField(blank=True)

    def __str__(self):
        return self.title


class Skill(models.Model):
    resume = models.ForeignKey('Resume', on_delete=models.CASCADE, related_name='skills')
    name = models.CharField(max_length=100)
    level = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.name


class Hobby(models.Model):
    resume = models.ForeignKey('Resume', on_delete=models.CASCADE, related_name='hobbies')
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Language(models.Model):
    resume = models.ForeignKey('Resume', on_delete=models.CASCADE, related_name='languages')
    name = models.CharField(max_length=100)
    proficiency = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.name
