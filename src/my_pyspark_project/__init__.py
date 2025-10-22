"""
Package entry for my_pyspark_project.

This module previously executed Spark code at import time which made importing
the package run Spark automatically. Export a `main()` function and a guard
so the code only runs when executed directly:

	python -m my_pyspark_project

or

	python src/my_pyspark_project/__init__.py
"""
from pyspark.sql import SparkSession


def main():
	"""Create a SparkSession, a small test DataFrame, show it, and stop Spark."""
	spark = SparkSession.builder.appName("TestApp").getOrCreate()
	data = [("Alice", 1), ("Bob", 2)]
	df = spark.createDataFrame(data, ["name", "id"])
	df.show()
	spark.stop()


if __name__ == "__main__":
	main()