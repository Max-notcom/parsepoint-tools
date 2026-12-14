"""Convert a PDF to Markdown, with OCR for scanned pages (pip install apify-client)."""
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("parsepoint/pdf-to-markdown-ocr").call(run_input={
    "fileUrls": ["https://raw.githubusercontent.com/mozilla/pdf.js/master/web/compressed.tracemonkey-pldi-09.pdf"],
    "outputFormat": "markdown",
    "ocrMode": "auto",
    "maxPagesPerFile": 3,
})
for doc in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(doc["fileName"], doc["status"], doc.get("pageCount"))
    print(doc.get("markdown", "")[:1000])
