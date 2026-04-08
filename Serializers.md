1️⃣ Custom Serializer (Serializer)

A custom serializer is defined manually using serializers.Serializer. You explicitly specify each field.
This gives full control over the fields, validation, and representation.

```python
from rest_framework import serializers

class BookSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    title = serializers.CharField()
    author = serializers.CharField()
    pages = serializers.IntegerField()

2️⃣ Base Serializer (ModelSerializer + Meta)

A ModelSerializer automatically creates fields based on a Django model.
It’s simpler and requires less code, but gives slightly less control over each individual field.
```

```python
from rest_framework import serializers
from .models import Book

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ["id", "title", "author", "pages"]


✅ Key difference:
```

Custom Serializer → manually define all fields, more flexibility.

ModelSerializer → fields generated from the model, quicker and simpler.


 








# Django REST Framework: Validation

---

## 1️⃣ Field-level Validation

- Checks **one field** at a time.  
- Method: `validate_<field_name>`  
- Argument: `value` (value of the field)  
- Return `value` if valid, raise `ValidationError` if invalid.

```python
def validate_title(self, value):
    if not value[0].isupper():
        raise serializers.ValidationError("Title must start with a capital letter")
    return value




2️⃣ Object-level Validation

Checks all fields together.

Method: validate

Argument: data (all fields as a dict)

Return data if valid, raise ValidationError if invalid.

def validate(self, data):
    if data["pages"] <= 0:
        raise serializers.ValidationError("Pages must be greater than zero")
    return data

✅ Key Difference

Field-level → validates a single field.

Object-level → validates multiple fields together.










## Django REST Framework: Nested Serializer

- Nested serializer allows you to **include related objects** inside a serializer.  
- Useful when one model has a relationship to another (e.g., ForeignKey).

```python
from rest_framework import serializers

class AuthorSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField()

class BookSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    title = serializers.CharField()
    pages = serializers.IntegerField()
    author = AuthorSerializer()  # nested



from rest_framework import serializers
from .models import Book, Author

class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ["id", "name"]

class BookSerializer(serializers.ModelSerializer):
    author = AuthorSerializer()  # nested

    class Meta:
        model = Book
        fields = ["id", "title", "pages", "author"]



EXAMPLE OUTPUT
```js
{
  "id": 1,
  "title": "1984",
  "pages": 300,
  "author": {
    "id": 1,
    "name": "George Orwell"
  }
}








# Django REST Framework: Custom to_representation

- `to_representation` allows customizing **how serializer outputs data**.  
- You can add or modify fields in the final JSON.

```python
from rest_framework import serializers

class AuthorSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField()

class BookSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    title = serializers.CharField()
    pages = serializers.IntegerField()
    author = AuthorSerializer()

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["title_upper"] = instance["title"].upper()
        rep["is_big_book"] = instance["pages"] > 200
        return rep



from rest_framework import serializers

class BookSerializer(serializers.ModelSerializer):
    title_upper = serializers.SerializerMethodField()  # только для чтения

    class Meta:
        model = Book
        fields = ["id", "title", "pages", "title_upper"]

    def get_title_upper(self, obj):
        return obj.title.upper()





        