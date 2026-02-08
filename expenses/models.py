from django.db import models

class Expense(models.Model):
    amount = models.FloatField()
    category = models.CharField(max_length=50)
    date = models.DateField()

    def __str__(self):
        return f"{self.category} - {self.amount}"
