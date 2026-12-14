#!/bin/sh
# Call the APIs through RapidAPI. Set RAPIDAPI_KEY to your own RapidAPI key.

curl -X POST "https://job-finder16.p.rapidapi.com/run-sync-get-dataset-items" \
  -H "X-RapidAPI-Key: $RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: job-finder16.p.rapidapi.com" \
  -H "Content-Type: application/json" \
  -d '{"companies":["greenhouse:airbnb","lever:palantir"],"keywords":["engineer"],"maxJobsPerCompany":5}'

curl -X POST "https://pdf-to-markdown-text-converter-with-ocr.p.rapidapi.com/run-sync-get-dataset-items" \
  -H "X-RapidAPI-Key: $RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: pdf-to-markdown-text-converter-with-ocr.p.rapidapi.com" \
  -H "Content-Type: application/json" \
  -d '{"fileUrls":["https://raw.githubusercontent.com/mozilla/pdf.js/master/web/compressed.tracemonkey-pldi-09.pdf"],"maxPagesPerFile":3}'
