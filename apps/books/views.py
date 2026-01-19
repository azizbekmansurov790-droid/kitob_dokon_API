from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import book
from .serializers import bookSerializer


class bookListAPIView(APIView):
    def get(self, request):
        books = book.objects.all()
        serializer = bookSerializer(books, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class bookDetailAPIView(APIView):
    def get(self, request, pk):
        try:
            book_instance = book.objects.get(pk=pk)
        except book.DoesNotExist:
            return Response(
                {'detail': 'Kitob topilmadi'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = bookSerializer(book_instance)
        return Response(serializer.data, status=status.HTTP_200_OK)


class bookCreateAPIView(APIView):
    def post(self, request):
        serializer = bookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class bookUpdateAPIView(APIView):
    def get(self, request, pk):
        try:
            book_instance = book.objects.get(pk=pk)
        except book.DoesNotExist:
            return Response(
                {'detail': 'Kitob topilmadi'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = bookSerializer(book_instance)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, pk):
        try:
            book_instance = book.objects.get(pk=pk)
        except book.DoesNotExist:
            return Response(
                {'detail': 'Kitob topilmadi'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = bookSerializer(book_instance, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        try:
            book_instance = book.objects.get(pk=pk)
        except book.DoesNotExist:
            return Response(
                {'detail': 'Kitob topilmadi'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = bookSerializer(book_instance, data=request.data,
        partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class bookDeleteAPIView(APIView):
    def delete(self, request, pk):
        try:
            book_instance = book.objects.get(pk=pk)
        except book.DoesNotExist:
            return Response(
                {'detail': 'Kitob topilmadi'},
                status=status.HTTP_404_NOT_FOUND
            )

        book_instance.delete()
        return Response(
            {'detail': 'Kitob o\'chirildi'},
            status=status.HTTP_204_NO_CONTENT
        )


class bookListCreateAPIView(APIView):
    def get(self, request):  # ✅ pk o'chirildi
        books = book.objects.all()
        serializer = bookSerializer(books, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = bookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class bookRUDAPIView(APIView):
    def get(self, request, pk):
        try:
            book_instance = book.objects.get(pk=pk)
        except book.DoesNotExist:
            return Response(
                {'detail': 'Kitob topilmadi'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = bookSerializer(book_instance)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, pk):
        try:
            book_instance = book.objects.get(pk=pk)
        except book.DoesNotExist:
            return Response(
                {'detail': 'Kitob topilmadi'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = bookSerializer(book_instance, data=request.data)  # ✅ book_instance
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        try:
            book_instance = book.objects.get(pk=pk)
        except book.DoesNotExist:
            return Response(
                {'detail': 'Kitob topilmadi'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = bookSerializer(book_instance, data=request.data, partial=True)  # ✅ book_instance
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        try:
            book_instance = book.objects.get(pk=pk)
        except book.DoesNotExist:
            return Response(
                {'detail': 'Kitob topilmadi'},
                status=status.HTTP_404_NOT_FOUND
            )

        book_instance.delete()
        return Response(
            {'detail': 'Kitob o\'chirildi'},
            status=status.HTTP_204_NO_CONTENT
        )