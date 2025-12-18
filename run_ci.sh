#!/bin/bash
set -e

pip install -r requirements.txt
pytest


# bash run_ci.sh

# podman build -t number-to-word .
# podman run number-to-word

