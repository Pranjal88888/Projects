class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()

    student = Student.objects.all()