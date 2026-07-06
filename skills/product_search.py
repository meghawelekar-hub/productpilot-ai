def search_products(product=None, brand=None, budget=None):
    """
    Mock product search skill (MCP backend logic).
    """

    sample_products = [
        {
            "name": "OnePlus 12R",
            "brand": "OnePlus",
            "product": "phone",
            "price": 42999
        },
        {
            "name": "Nothing Phone (2)",
            "brand": "Nothing",
            "product": "phone",
            "price": 38999
        },
        {
            "name": "Samsung Galaxy S23 FE",
            "brand": "Samsung",
            "product": "phone",
            "price": 47999,
            "processor": "Exynos 2200",
            "camera": "50MP Triple Camera",
            "battery": "4500mAh",
            "display": "6.4-inch AMOLED 120Hz",
            "charging": "25W Fast Charging",
            "gaming": "Good"
        }
    ]

    filtered_products = []
    closest_products = []

    for item in sample_products:

        # normalize values
        item_brand = item["brand"].lower()
        item_product = item["product"].lower()

        brand_match = True if brand is None else item_brand == brand.lower()
        if product is None:
            product_match = True

        elif product.lower() == item_product:
            product_match = True

        elif product.lower() == item["name"].lower():
            product_match = True

        else:
            product_match = False
            
        budget_match = True if budget is None else item["price"] <= budget

        # exact match set
        if brand_match and product_match and budget_match:
            filtered_products.append(item)

        # "closest match" = correct product + brand even if over budget
        if brand_match and product_match:
            closest_products.append(item)

    return filtered_products, closest_products