from django.http import HttpResponse
from django.db.models import Sum
from .models import Expense
import matplotlib.pyplot as plt

def home(request):
    data = Expense.objects.values('category').annotate(total=Sum('amount'))

    categories = []
    totals = []

    for item in data:
        categories.append(item['category'])
        totals.append(item['total'])

    plt.figure()
    plt.bar(categories, totals)
    plt.xlabel("Category")
    plt.ylabel("Amount")
    plt.title("Expense by Category")
    plt.savefig("chart.png")
    plt.close()

    return HttpResponse("Chart created! Check project folder for chart.png")
