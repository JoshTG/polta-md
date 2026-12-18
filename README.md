# Polta MD
_Markdown table integration for polta_

# Core Concepts

The `polta md` package allows you to extract and export markdown tables in your `polta` project.

## Functions

| function | description|
| ----- | ----- |
| `md_to_df` | Converts a `markdown` table to a `polars` DataFrame |
| `df_to_md` | Converts a `polars` DataFrame to a `markdown` table |

# Testing

This project uses `pytest` for its tests, all of which exist in the `tests` directory. Below are recommended testing options.

## Run Tests via VS Code

There is a `Testing` tab in the left-most menu by default that allows you to run `pytest` tests in bulk or individually.

## Run Tests via Poetry
To execute tests using `poetry`, run this command in your terminal at the top-level directory:

```sh
poetry run pytest tests/ -vvv -s
```

##  Check Test Coverage

To check the overall test coverage, use the `pytest-cov` package by running this command in your terminal at the top-level directory:

```sh
poetry run pytest --cov=polta_md tests/ -vvv -s
```

If you do not have 100% coverage, you can see which lines of code are not covered by running this command:

```sh
poetry run coverage report -m
```

## Linting

This repository uses `ruff` as its linter.

To lint the code, run the following command in your terminal at the top-level directory:

```sh
poetry run ruff check
```

# License

This project exists under the `MIT License`.

## Acknowledgements

The `polta-md` project uses third-party dependencies that use the following permissive open-source licenses:

1. `Apache Software License (Apache-2.0)`
3. `MIT License`

Below are the top-level packages with their licenses.

| Package | Version | Purpose | License |
| ------- | ------- | ------- | ------- |
| [pip](https://github.com/pypa/pip) | >=25.1.1, <25.2.0 | Installs Python packages for the virtual environment | MIT License |
| [polars](https://github.com/pola-rs/polars) | >=1.30.0, <1.31.0 | Executes DataFrame transformation | MIT License |
| [pytest](https://github.com/pytest-dev/pytest) | >=8.3.5, <8.4.0 | Runs test cases for unit testing | MIT License |
| [pytest-cov](https://github.com/pytest-dev/pytest-cov) | >=6.2.1, <6.3.0 | Applies test coverage to pytest runs | MIT License |
| [ruff](https://github.com/astral-sh/ruff) | >=0.12.3, <0.13.0 | Executes linting checks in the repository | MIT License |
| [ruff-action](https://github.com/astral-sh/ruff-action) | latest | Executes a ruff check in the GitHub workflow | Apache Software License (Apache-2.0) |

# Contributing

Because this project is open-source, contributions are most welcome by following these steps:

1. Submit the contribution request to the [issues page](https://github.com/JoshTG/polta-md/issues).
2. Await signoff/feedback from a repository administrator.
3. Clone the repository into your local machine.
4. Create a descriptive feature branch.
5. Make the desired changes.
6. Fully test the desired changes using `tests` directory. Ensure you have 100% `pytest` test coverage and the code passes a `ruff check`.
7. Uptick the `poetry` project version appropriately using standard semantic versioning.
8. Create a merge request into the `main` branch of the official `polta-md` project and assign it initially to @JoshTG.
9. Once the merge request is approved and merged, an administrator will schedule a release cycle and deploy the changes using a new release tag.

# Contact

You may contact the main contributor, [JoshTG](https://github.com/JoshTG), by sending an email to this address: jgillilanddata@gmail.com.
