from django.urls import path

from . import views

urlpatterns = [
    path('about_me/', views.AboutMeView.as_view(), name='about_me'),
    path('favorite_authors', views.FavoriteAuthorsView.as_view(), name='fav_authors'),
    path('show_date_time', views.ShowDateTimeView.as_view(), name='show_date_time'),

    path('', views.BookListView.as_view(), name='book_list'),
    path('book_list/<int:id>/', views.BookDetailView.as_view(), name='book_detail'),
    path('create_book/', views.CreateBookView.as_view(), name='add_book'),
    path('book_list/<int:id>/update/', views.UpdateBookView.as_view(), name='update_book'),
    path('book_list/<int:id>/delete/', views.DeleteBookView.as_view(), name='delete-book'),
    path('serch/', views.SearchView.as_view(), name='search'),
]