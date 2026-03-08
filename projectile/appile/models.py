from django.db import models

class Students(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    grade = models.CharField(max_length=10)

    def __str__(self):
        return self.name

class Lectors(models.Model):
    name = models.CharField(max_length=100)
    department = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class Recomendations_requests(models.Model):
    student = models.ForeignKey(Students, on_delete=models.CASCADE)
    lector = models.ForeignKey(Lectors, on_delete=models.CASCADE)
    request_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.name} - {self.lector.name} - {self.request_date}"

class Recomendations_responses(models.Model):
    request = models.ForeignKey(Recomendations_requests, on_delete=models.CASCADE)
    response_date = models.DateField(auto_now_add=True)
    response_text = models.TextField()

    def __str__(self):
        return f"{self.request.student.name} - {self.request.lector.name} - {self.response_date}"
    
class Skills(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name
    
