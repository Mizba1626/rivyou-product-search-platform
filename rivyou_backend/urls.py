from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse

from rest_framework import permissions

from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(


openapi.Info(

    title="Rivyou Product Search API",

    default_version="v1",

    description="""
```

JWT Authentication + Product Search API

Features:

* Register
* Login
* Logout
* Product Search
* Product Detail
* Category Filter
  """,

  ),

  public=True,

  permission_classes=[permissions.AllowAny],

  authentication_classes=[],

)

def home(request):


 return JsonResponse({

    "message": "Rivyou Product Search API Running"

})


urlpatterns = [


path(
    "",
    home
),

path(
    "admin/",
    admin.site.urls
),

path(
    "api/auth/",
    include(
        "accounts.urls"
    )
),

path(
    "api/products/",
    include(
        "products.urls"
    )
),

path(

    "swagger/",

    schema_view.with_ui(

        "swagger",

        cache_timeout=0

    ),

    name="schema-swagger-ui",

),

path(

    "redoc/",

    schema_view.with_ui(

        "redoc",

        cache_timeout=0

    ),

    name="schema-redoc",

),

]
