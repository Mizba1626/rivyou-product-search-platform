
from django.db import models

class Product(models.Model):

    product_name = models.CharField(max_length=255)

    product_description = models.TextField()

    category = models.CharField(
        max_length=100,
        db_index=True
    )

    tags = models.TextField()

    def get_tags(self):
        return [
            tag.strip().lower()
            for tag in self.tags.split(',')
            if tag.strip()
        ]

    def __str__(self):
        return self.product_name