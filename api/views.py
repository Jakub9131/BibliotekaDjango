from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Author, Book
from .serializers import AuthorSerializer, BookSerializer

class AuthorList(APIView):
    def get(self, request):
        authors = Author.objects.all()
        serializer = AuthorSerializer(authors, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = AuthorSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class AuthorDetail(APIView):
    def get_object(self, pk):
        try: return Author.objects.get(pk=pk)
        except: return None

    def get(self, request, pk):
        author = self.get_object(pk)
        if not author: return Response(status=status.HTTP_404_NOT_FOUND)
        return Response(AuthorSerializer(author).data)

    def put(self, request, pk):
        author = self.get_object(pk)
        if not author: return Response(status=status.HTTP_404_NOT_FOUND)
        serializer = AuthorSerializer(author, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(None, status=status.HTTP_204_NO_CONTENT)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        author = self.get_object(pk)
        if not author: return Response(status=status.HTTP_404_NOT_FOUND)
        author.delete()
        return Response(None, status=status.HTTP_204_NO_CONTENT)

class BookList(APIView):
    def get(self, request):
        author_id = request.query_params.get('authorId')
        books = Book.objects.filter(author_id=author_id) if author_id else Book.objects.all()
        return Response(BookSerializer(books, many=True).data)

    def post(self, request):
        # 1. NAJPIERW sprawdzamy czy autor w ogóle istnieje (Wymóg statusu 404)
        author_id = request.data.get('authorId')
        if author_id:
            try:
                if not Author.objects.filter(id=author_id).exists():
                    return Response(None, status=status.HTTP_404_NOT_FOUND)
            except (ValueError, TypeError):
                return Response(None, status=status.HTTP_404_NOT_FOUND)

        serializer = BookSerializer(data=request.data)
        
        # 2. Następnie walidujemy resztę (Wymóg statusu 400 dla roku)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        # Jeśli dojdziemy tutaj, to znaczy, że autor istnieje, ale np. rok jest ujemny
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class BookDetail(APIView):
    def get_object(self, pk):
        try: return Book.objects.get(pk=pk)
        except: return None

    def get(self, request, pk):
        book = self.get_object(pk)
        if not book: return Response(None, status=status.HTTP_404_NOT_FOUND)
        return Response(BookSerializer(book).data)

    def put(self, request, pk):
        book = self.get_object(pk)
        if not book: return Response(None, status=status.HTTP_404_NOT_FOUND)

        # Logika dla PUT (identyczna jak w POST)
        author_id = request.data.get('authorId')
        if author_id and not Author.objects.filter(id=author_id).exists():
            return Response(None, status=status.HTTP_404_NOT_FOUND)

        serializer = BookSerializer(book, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(None, status=status.HTTP_204_NO_CONTENT)
            
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        book = self.get_object(pk)
        if not book: return Response(None, status=status.HTTP_404_NOT_FOUND)
        book.delete()
        return Response(None, status=status.HTTP_204_NO_CONTENT)