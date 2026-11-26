#!/usr/bin/env bash

urls=(
    https://example.com
    https://github.com
    https://localhost:8000/health
)

failed=0

for url in "${urls[@]}" ; do
    code=$(curl -s -o /dev/null -w "%{http_code}" --max-time 5 "$url")
    
    if [[ $code -ge 200 && $code -lt 400 ]]; then
        echo "OK  $url -> $code"
    else
        echo "FAIL $url -> $code"
        failed=1
    fi
done

exit $failed
