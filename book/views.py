from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from django.utils import timezone
from book.models import  Book
from book.forms import BookForm
from django.core.paginator import Paginator
from django.db.models import F
from django.views import View

class AboutMeView(View):
    def get(self, request):
        return HttpResponse('I am Batman')

class FavoriteAuthorsView(View):
    def get(self, request):
        return HttpResponse('My favorite arthurs are John Ronald Reuel Tolkien and Ray Bradbury')

class ShowDateTimeView(View):
    def get(self, request):
        local_now = timezone.localtime(timezone.now())
        date_D_M_Y_format = local_now.strftime('%d.%m.%Y')
        time_H_M_S_format = local_now.strftime('%H:%M:%S')
        return HttpResponse(f'Today is {date_D_M_Y_format} and the time is {time_H_M_S_format}')

class BookListView(View):
    def get(self, request):
        book_list = Book.objects.all().order_by('-id')
        paginator_book = Paginator(book_list, 3)
        page = request.GET.get('page')
        page_obj = paginator_book.get_page(page)
        return render(request, 'book_list.html', {'book_list': page_obj})


class BookDetailView(View):
    def get(self, request, id):
        book_id = get_object_or_404(Book, id=id)
        views_book = request.session.get('viewed_book', [])
        if id not in views_book:
            book_id.views = F('views') + 1
            book_id.save()
            book_id.refresh_from_db()
        views_book.append(id)
        request.session['viewed_book'] = views_book
        return render(request, 'book_detail.html', {'book_id': book_id})

class CreateBookView(View):
    def get(self, request):
        form_obj = BookForm()
        return render(request, 'create_book.html', {'form': form_obj})

    def post(self, request):
        form_obj = BookForm(request.POST, request.FILES)
        if form_obj.is_valid():
            form_obj.save()
            return redirect('book_list')
        return render(request, 'create_book.html', {'form': form_obj})

class UpdateBookView(View):
    def get(self, request, id):
        book_id = get_object_or_404(Book, id=id)
        form_obj = BookForm(instance=book_id)
        return render(request, 'update_book.html', {'form': form_obj, 'book_id': book_id})

    def post(self, request, id):
        book_id = get_object_or_404(Book, id=id)
        form_obj = BookForm(request.POST, request.FILES, instance=book_id)
        if form_obj.is_valid():
            form_obj.save()
            return redirect('book_list')
        return render(request, 'update_book.html', {'form': form_obj, 'book_id': book_id})

class DeleteBookView(View):
    def get(self, request, id):
        book_id = get_object_or_404(Book, id=id)
        book_id.delete()
        return redirect('book_list')

class SearchView(View):
    def get(self, request):
        query = request.GET.get('q', '')
        if query:
            book_list = Book.objects.filter(title__icontains=query)
            return render(request, 'book_list.html', {'book_list': book_list})
        return HttpResponse("We don't have this book")