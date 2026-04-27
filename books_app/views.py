from django.shortcuts import render
from django.db.models import F, Sum, Min, Max, Avg, Count, Q
from .models import Book, Publisher


def lab9_task1(request):
    total_books_sum = Book.objects.aggregate(total=Sum('quantity'))['total'] or 1
    books = Book.objects.annotate(
        availability_pct=(F('quantity') * 100.0 / total_books_sum)
    )
    return render(request, 'books_app/task1.html', {'books': books})


def publisher_tasks(request, task_num):
    publishers = Publisher.objects.all()
    template = 'books_app/publisher_tasks.html'

    if task_num == "2":
        publishers = Publisher.objects.annotate(total_stock=Sum('book__quantity'))
    elif task_num == "3":
        publishers = Publisher.objects.annotate(oldest_book=Min('book__pubdate'))
    elif task_num == "4":
        publishers = Publisher.objects.annotate(
            avg_price=Avg('book__price'),
            min_price=Min('book__price'),
            max_price=Max('book__price')
        )
    elif task_num == "5":
        publishers = Publisher.objects.annotate(
            high_rated_count=Count('book', filter=Q(book__rating__gt=3))
        )
    elif task_num == "6":
        publishers = Publisher.objects.annotate(
            filtered_count=Count('book', filter=Q(book__price__gt=50, book__quantity__lt=5, book__quantity__gte=1))
        )

    return render(request, template, {'publishers': publishers, 'task_num': task_num})


def lab9_menu(request):
    return render(request, 'books_app/lab9_menu.html')