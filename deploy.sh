#!/bin/bash
set -e

command -v helm >/dev/null 2>&1 || { echo "No Helm found"; exit 1; }

helm upgrade --install webapp ./helm/webapp --namespace dspz9c --create-namespace
helm status webapp -n dspz9c