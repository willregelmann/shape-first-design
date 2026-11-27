#!/bin/sh
# Copies the fixture project into the case's workspace (the current directory),
# then this case's overlay: a built Remind for the new feature to combine with.
set -e
cp -RL "$(dirname "$0")/fixture/." .
cp -RL "$(dirname "$0")/overlay/." .
