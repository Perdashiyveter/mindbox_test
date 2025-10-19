import unittest
from pyspark.sql import SparkSession, Row
from pyspark.sql.types import StructType, StructField, IntegerType
from products_with_categories import get_products_with_categories


class TestProductsWithCategories(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.spark = SparkSession.builder.master("local[*]").appName("ProductsCategoriesTest").getOrCreate()

    @classmethod
    def tearDownClass(cls):
        cls.spark.stop()

    def test_products_with_and_without_categories(self):
        products_df = self.spark.createDataFrame([
            (1, "Молоко"),
            (2, "Хлеб"),
            (3, "Сыр"),
        ], ["id", "name"])

        categories_df = self.spark.createDataFrame([
            (1, "Молочные продукты"),
            (2, "Выпечка"),
        ], ["id", "name"])

        product_categories_df = self.spark.createDataFrame([
            (1, 1),
            (2, 2),
        ], ["product_id", "category_id"])

        result_df = get_products_with_categories(
            self.spark, products_df, categories_df, product_categories_df
        )

        expected = [
            Row(product_name="Молоко", category_name="Молочные продукты"),
            Row(product_name="Хлеб", category_name="Выпечка"),
            Row(product_name="Сыр", category_name=None)
        ]

        result_rows = result_df.collect()

        self.assertEqual(
            sorted(result_rows, key=lambda r: r.product_name),
            sorted(expected, key=lambda r: r.product_name)
        )

    def test_empty_relations(self):
        """Проверяем случай, когда связи между продуктами и категориями отсутсьвуют"""
        products_df = self.spark.createDataFrame([
            (1, "Вода"),
            (2, "Добрый Кола"),
        ], ["id", "name"])

        categories_df = self.spark.createDataFrame([
            (1, "Напитки"),
        ], ["id", "name"])

        schema = StructType([
            StructField("product_id", IntegerType(), True),
            StructField("category_id", IntegerType(), True)
        ])

        product_categories_df = self.spark.createDataFrame([], schema)

        result_df = get_products_with_categories(
            self.spark, products_df, categories_df, product_categories_df
        )

        result_df = get_products_with_categories(
            self.spark, products_df, categories_df, product_categories_df
        )

        expected = [
            Row(product_name="Вода", category_name=None),
            Row(product_name="Добрый Кола", category_name=None),
        ]

        result_rows = result_df.collect()

        self.assertEqual(
            sorted(result_rows, key=lambda r: r.product_name),
            sorted(expected, key=lambda r: r.product_name)
        )


if __name__ == "__main__":
    unittest.main(argv=[''], exit=False)