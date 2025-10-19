def get_products_with_categories(spark, products_df, categories_df, product_categories_df):
    product_with_links = products_df.join(
        product_categories_df,
        products_df.id == product_categories_df.product_id,
        how="left"
    )

    full_df = product_with_links.join(
        categories_df,
        product_with_links.category_id == categories_df.id,
        how="left"
    )

    result_df = full_df.select(
        products_df.name.alias("product_name"),
        categories_df.name.alias("category_name")
    )

    return result_df
