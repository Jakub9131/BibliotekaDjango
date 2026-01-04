from rest_framework import serializers
from .models import Author, Book

class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ['id', 'first_name', 'last_name']

    def to_representation(self, instance):
        ret = super().to_representation(instance)
        # Elm oczekuje ID jako liczby (Int)
        ret['id'] = int(ret['id'])
        return ret

class BookSerializer(serializers.ModelSerializer):
    author = AuthorSerializer(read_only=True)
    authorId = serializers.PrimaryKeyRelatedField(
        source='author',
        queryset=Author.objects.all(),
        write_only=True
    )

    class Meta:
        model = Book
        fields = ['id', 'title', 'year', 'author', 'authorId']

    # TUTAJ BYŁ BŁĄD - upewnij się, że if jest wcięty względem def
    def validate_year(self, value):
        if value < 0:
            raise serializers.ValidationError("Rok nie może być ujemny.")
        return value

    def to_representation(self, instance):
        ret = super().to_representation(instance)
        # Konwersja na liczby dla zgodności z main.js
        ret['id'] = int(ret['id'])
        ret['year'] = int(ret['year'])
        if ret.get('author'):
            ret['author']['id'] = int(ret['author']['id'])
        return ret