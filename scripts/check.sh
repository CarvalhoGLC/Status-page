#!/usr/bin/env bash

for url in https://example.com https://github.com https://localhost:2100; do
    code=$(curl -s -o /dev/null -w "%{http_code}" "$url")
    
    if [[ $code == 200 ]]; then
        echo "OK -> $code"
    else
        echo "FAIL -> $code"
    fi
done
