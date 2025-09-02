#!/bin/bash

cd /home/fr/fr_jp342/my-hhbbtt-analysis-project/

exit 1

echo ""
echo Checking rivet version:
rivet --version
echo ""


./run_athena_14TeV.sh $1 $2