#!/bin/sh
set -e

MODE=${LOCUST_MODE:-master}

if [ "$MODE" = "master" ]; then
    exec locust \
        -f app/locustfile.py \
        --master \
        --web-port=${LOCUST_PORT:-8089} \
        --host=${TARGET_HOST}
fi

if [ "$MODE" = "worker" ]; then
    exec locust \
        -f app/locustfile.py \
        --worker \
        --master-host=${MASTER_HOST:-locust-master}
fi
