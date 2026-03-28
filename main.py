import argparse
import json
import os
import sys
import logging

# Configure professional logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%H:%M:%S'
)
logger = logging.getLogger("InvoiceParser")

from invoice_parser.client import InvoiceParserClient
from invoice_parser.audit import validate_and_audit

def main():
    parser = argparse.ArgumentParser(description="Invoice Parser CORE - AI Extraction & Forensic Audit")
    parser.add_argument("--file", required=True, help="Path to the invoice (PDF/Image)")
    parser.add_argument("--api-key", help="Gemini API Key (optional if in environment)")
    parser.add_argument("--out", help="Output file path (default: stdout)")
    
    args = parser.parse_args()

    if not os.path.exists(args.file):
        print(f"Error: File not found: {args.file}")
        sys.exit(1)

    logger.info(f"Initialized Parser Client.")
    try:
        client = InvoiceParserClient(api_key=args.api_key)
    except ValueError as e:
        logger.error(f"Initialization Failed: {e}")
        sys.exit(1)

    logger.info(f"Extracting data from {args.file} using AI...")
    raw_data = client.extract(args.file)
    
    if not raw_data:
        logger.error("AI returned empty response.")
        sys.exit(1)

    logger.info(f"Performing Forensic Audit & Math Validation...")
    audited_data = validate_and_audit(raw_data)

    output = json.dumps(audited_data, indent=2)
    
    if args.out:
        with open(args.out, "w") as f:
            f.write(output)
        print(f"[+] Results saved to {args.out}")
    else:
        print("\n--- FINAL RESULTS ---\n")
        print(output)

if __name__ == "__main__":
    main()
