
from django.core.management.base import BaseCommand
from products.models import Product
import pandas as pd


class Command(BaseCommand):

    def add_arguments(self, parser):
        parser.add_argument("csv_file")

    def handle(self, *args, **options):

        csv_file = options["csv_file"]

        df = pd.read_csv(csv_file)

        Product.objects.all().delete()

        count = 0

        for _, row in df.iterrows():

            Product.objects.create(
                product_name=row["product_name"],
                product_description=row["product_description"],
                category=row["category"],
                tags=row["tags"]
            )

            count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Imported {count} products"
            )
        )