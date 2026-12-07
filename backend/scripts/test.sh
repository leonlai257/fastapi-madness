#!/usr/bin/env bash

set -e
set -x

FASTAPI_ENV=development python -m scripts.run_backend_tests
coverage report
coverage html --title "${@-coverage}"
