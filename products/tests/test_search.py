
from django.test import TestCase
from products.models import Product
from products.services.search_service import calculate_score
class SearchTests(TestCase):
    def test_category_rank(self):
        p=Product(product_name='A',product_description='B',category='Smartphones',tags='5g')
        s,_=calculate_score(p,'smartphone')
        self.assertTrue(s>0)
