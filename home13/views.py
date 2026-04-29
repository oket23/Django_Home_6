from django.shortcuts import render
from django.core.paginator import Paginator
from .forms import AppReviewForm, BookReviewForm, PersonSearchForm
from .models import Person

def app_review_view(request):
    data = None
    if request.method == "POST":
        form = AppReviewForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
    else:
        form = AppReviewForm()

    return render(request, "tools/app_review.html", {"form": form, "data": data})

def book_review_view(request):
    data = None
    if request.method == "POST":
        form = BookReviewForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
    else:
        form = BookReviewForm()

    return render(request, "tools/book_review.html", {"form": form, "data": data})

def person_search_view(request):
    form = PersonSearchForm(request.GET)
    persons = Person.objects.all()

    full_name_query = request.GET.get('full_name', '')
    city_query = request.GET.get('city', '')

    if full_name_query:
        persons = persons.filter(full_name__icontains=full_name_query)
    if city_query:
        persons = persons.filter(city__icontains=city_query)

    paginator = Paginator(persons, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        "form": form,
        "page_obj": page_obj,
        "full_name_query": full_name_query,
        "city_query": city_query
    }
    return render(request, "tools/person_search.html", context)