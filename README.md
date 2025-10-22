# my-pyspark-project

A simple PySpark project demonstrating how to create a SparkSession and work with DataFrames.

## Prerequisites

- Python 3.9+
- Java 17 (for PySpark)
- Poetry (for dependency management)

## Setup

1. **Install Java 17** (if not already installed):

```bash
brew install openjdk@17
```

2. **Configure JAVA_HOME** in `~/.zshrc`:

```bash
export JAVA_HOME="$(/usr/libexec/java_home -v 17)"
export PATH="$JAVA_HOME/bin:$PATH"
```

Then reload your shell:

```bash
source ~/.zshrc
```

3. **Install dependencies** with Poetry:

```bash
poetry install
```

## Running the Project

### Option 1: Using Poetry console script (recommended)

```bash
poetry run my_pyspark_project
```

### Option 2: Running the module directly

```bash
poetry run python src/my_pyspark_project/__init__.py
```

### Option 3: Using Python module syntax

```bash
export PYTHONPATH=src
poetry run python -m my_pyspark_project
```

## Expected Output

You should see Spark startup logs followed by a simple DataFrame:

```
+-----+---+
| name| id|
+-----+---+
|Alice|  1|
|  Bob|  2|
+-----+---+
```

## Troubleshooting

### Issue: PySpark hangs on startup with no output

**Solution**: Ensure `SPARK_HOME` is **not** set in your environment. PySpark bundles its own Spark JARs, and setting `SPARK_HOME` to a Homebrew-installed Spark can cause conflicts.

If you have `SPARK_HOME` in your `~/.zshrc`, comment it out:

```bash
# export SPARK_HOME=$(brew --prefix apache-spark)  # Comment this out
```

### Issue: Java not found or JAVA_HOME errors

**Check Java installation**:

```bash
java -version
```

**Set JAVA_HOME correctly** (macOS):

```bash
export JAVA_HOME="$(/usr/libexec/java_home -v 17)"
```

### Issue: Native Hadoop library warning

The warning `Unable to load native-hadoop library` is expected on macOS and can be safely ignored. PySpark will use built-in Java classes instead.

## Project Structure

```
my-pyspark-project/
├── pyproject.toml          # Poetry dependencies and console script config
├── README.md               # This file
├── src/
│   └── my_pyspark_project/
│       └── __init__.py     # Main application entry point
└── tests/
    └── __init__.py         # Test placeholder
```

## Development

The main code is in `src/my_pyspark_project/__init__.py`. The `main()` function:

1. Creates a SparkSession
2. Creates a small test DataFrame
3. Displays the DataFrame
4. Stops the Spark session

## Notes

- PySpark 4.0.1 is used (matches the bundled Spark version)
- Java 17 is recommended for PySpark 4.x
- The package uses a `main()` function with `if __name__ == "__main__"` guard to avoid side effects on import
