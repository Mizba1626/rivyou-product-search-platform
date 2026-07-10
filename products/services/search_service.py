
from products.models import Product

def search_products(query, limit=20):

    query = query.lower().strip()

    results = []

    products = Product.objects.all()

    for product in products:

        category = product.category.lower()
        tags = product.get_tags()

        name = product.product_name.lower()
        description = product.product_description.lower()

        score = 0
        reason = ""

        # Tier 1
        if query in category:

            score = 0.95 + (len(tags) * 0.001)

            reason = "Category match"

        # Tier 2
        elif any(query in tag for tag in tags):

            score = 0.75 if query in tags else 0.60

            reason = f"Tag match ({query})"

        # Tier 3
        elif query in name or query in description:

            score = 0.35

            reason = "Name/Description match"

        if score > 0:

            results.append({
                "id": product.id,
                "product_name": product.product_name,
                "category": product.category,
                "tags": tags,
                "relevance_score": round(score, 2),
                "rank_reason": reason
            })

    results.sort(
        key=lambda x: x["relevance_score"],
        reverse=True
    )

    return results[:limit]