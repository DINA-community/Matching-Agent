
Running Tests
=============

The Matching Agent project contains tests in several locations:

- ``tests/`` — core unit and integration tests
- ``plugins/asset_source/<plugin>/tests/`` — tests for asset-source plugins
- ``plugins/preprocessing/<plugin>/tests/`` — tests for preprocessing plugins

Running all tests
-----------------

To run the full test suite:

.. code-block:: bash

    uv run pytest -v -s

Running a single test or file
-----------------------------

You can execute an individual test file by passing its path:

.. code-block:: bash

    uv run pytest -v -s <path-to-test>

Example:

.. code-block:: bash

    uv run pytest -v -s tests/matcher/test_matching.py


Plugin-specific tests
---------------------

Plugin tests are included automatically when the corresponding plugin is installed
(e.g. via ``uv sync --extra <plugin>``).
If a plugin is not installed, its tests will be skipped.

Integration tests
^^^^^^^^^^^^^^^^^

ISDuBA
""""""

The integration tests require services to be running in the background and are not executed by default.
They are marked with ``integration``. To run them:

.. code-block:: bash

    ./dev/start-local-env.sh
    uv run python3 ./dev/isduba-set-sources.py
    uv run pytest -m integration

These tests are included in the CI workflow ``.github/workflows/integration.yml``.

NetBox
""""""

NetBox integration tests (``plugins/asset_source/netbox/tests/``) start their own NetBox with Docker Compose.

Tests with Coverage
^^^^^^^^^^^^^^^^^^^

To run tests with coverage reporting using ``pytest-cov``:

.. code-block:: bash

    uv run pytest --cov=dina --cov-report=html --cov-report=term

This generates an HTML coverage report in ``htmlcov/`` and prints a summary to the terminal.

**TL;DR**: Use ``--cov=<package>`` to measure coverage, and ``--cov-report=html`` or ``--cov-report=term`` to generate reports.

For more information:

- pytest documentation: https://docs.pytest.org/
- pytest-cov documentation: https://pytest-cov.readthedocs.io/


API Performance Tests
^^^^^^^^^^^^^^^^^^^^^

Run API performance tests with Locust:

.. code-block:: bash 
    
    uv run locust -f tests_api_performance --assetsync-host http://localhost:8992 --csafsync-host http://localhost:8991 --matcher-host http://localhost:8998


`match_pairs` Benchmark Tests
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Run the benchmark script for `match_pairs`:

.. code-block:: bash

    uv run python tests_benchmarks/test_match_pairs_benchmark.py --limits 10 20 30 --rounds 5 --threshold 50 --output-dir ./tests_benchmarks/reports_match_pairs_benchmark


Matcher Resource and Performance Tests
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Scenario A: increasing assets, constant CSAFs

.. code-block:: bash

    uv run python tests_benchmarks/test_measure_matcher_resources.py --pairs 5:30 10:30 15:30 20:30 25:30 30:30 --threshold 20 --output-dir ./tests_benchmarks/reports_measure_matcher_resources/plots_A


Scenario B: increasing CSAFs, constant assets

.. code-block:: bash

    uv run python tests_benchmarks/test_measure_matcher_resources.py --pairs 30:5 30:10 30:15 30:20 30:25 30:30 --threshold 20 --output-dir ./tests_benchmarks/reports_measure_matcher_resources/plots_B


Scenario C: symmetric scaling

.. code-block:: bash

    uv run python tests_benchmarks/test_measure_matcher_resources.py --pairs 5:5 10:10 15:15 20:20 25:25 30:30 --threshold 20 --output-dir ./tests_benchmarks/reports_measure_matcher_resources/plots_C


Scenario D: asymmetric scaling

.. code-block:: bash

    uv run python tests_benchmarks/test_measure_matcher_resources.py --pairs 5:30 10:30 15:30 30:5 30:10 30:15 --threshold 20 --output-dir ./tests_benchmarks/reports_measure_matcher_resources/plots_D
