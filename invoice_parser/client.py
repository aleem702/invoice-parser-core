import os
import json
import time
from google import genai
from google.genai import types

EXTRACT_SCHEMA = {
    "type": "object",
    "properties": {
        "invoices": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "vendor_name": {"type": "string"},
                    "invoice_number": {"type": "string"},
                    "invoice_date": {"type": "string"},
                    "invoice_totals": {
                        "type": "object",
                        "properties": {
                            "subtotal": {"type": "number"},
                            "tax_amount": {"type": "number"},
                            "grand_total": {"type": "number"},
                            "currency": {"type": "string"}
                        }
                    },
                    "items": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "description": {"type": "string"},
                                "quantity": {"type": "number"},
                                "rate": {"type": "number"},
                                "total": {"type": "number"}
                            }
                        }
                    }
                },
                "required": ["vendor_name", "invoice_totals"]
            }
        }
    },
    "required": ["invoices"]
}

class InvoiceParserClient:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.environ.get("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not found in environment or arguments.")
        self.client = genai.Client(api_key=self.api_key)

    def extract(self, file_path):
        """
        Extract structured data from a file using a multimodal LLM.
        """
        prompt = """
        Extract financial data from this invoice. Return clean JSON.
        - vendor_name: Full name of seller.
        - invoice_number: Primary document ID.
        - invoice_date: YYYY-MM-DD.
        - invoice_totals: subtotal, tax_amount, grand_total, currency.
        - items: list of line items with description, quantity, rate, total.
        """
        
        file_ext = os.path.splitext(file_path)[1].lower()
        mime_type = "application/pdf" if file_ext == ".pdf" else f"image/{file_ext[1:]}"
        
        with open(file_path, "rb") as f:
            file_data = f.read()

        contents = [
            types.Part.from_bytes(data=file_data, mime_type=mime_type),
            prompt
        ]
        
        response = self.client.models.generate_content(
            model="gemini-2.0-flash",
            contents=contents,
            config=types.GenerateContentConfig(
                response_mime_type='application/json',
                response_schema=EXTRACT_SCHEMA,
                temperature=0.0
            )
        )
        
        if response and response.text:
            return json.loads(response.text)
        return None
