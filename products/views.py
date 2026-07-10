from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .services.search_service import search_products
from .models import Product
from .serializers import ProductSerializer


class ProductSearchView(APIView):

    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(
        manual_parameters=[
            openapi.Parameter(
                "q",
                openapi.IN_QUERY,
                type=openapi.TYPE_STRING,
                description="Search query"
            ),
            openapi.Parameter(
                "limit",
                openapi.IN_QUERY,
                type=openapi.TYPE_INTEGER,
                description="Result limit"
            ),
        ]
    )
    def get(self, request):

        query = request.GET.get("q")

        limit = int(
            request.GET.get(
                "limit",
                20
            )
        )

        if not query:
            return Response(
                {
                    "error": "q parameter required"
                },
                status=400
            )

        results = search_products(
            query=query,
            limit=limit
        )

        return Response({
            "query": query,
            "total_results": len(results),
            "results": results
        })


class ProductDetailView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, id):

        try:

            product = Product.objects.get(
                id=id
            )

            serializer = ProductSerializer(
                product
            )

            return Response(
                serializer.data
            )

        except Product.DoesNotExist:

            return Response(
                {
                    "error": "Product not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )


class CategoryProductsView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, category):

        products = Product.objects.filter(
            category__icontains=category
        )

        serializer = ProductSerializer(
            products,
            many=True
        )

        return Response({
            "category": category,
            "count": products.count(),
            "results": serializer.data
        })