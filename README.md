# 📑 Invoice Parser CORE

**The Forensic Audit Layer for AI-Driven Accounting.**

`invoice-parser-core` is a lightweight, professional-grade engine designed to solve the "last mile" problem of AI invoice extraction: **data integrity**.

## 🚀 What it does
Transform messy, unstructured invoices (PDFs/Images) into verified, accounting-ready JSON. Unlike basic parsers, it includes a **Forensic Audit** layer that calculates and validates financial totals, normalizes international dates, and maps currencies automatically.

---

## 📦 Features
- **Deterministic Math Audit**: Automatically verifies `Subtotal + Tax = Grand Total`. Detects extraction hallucinations.
- **Intelligent Inference**: Reconstructs missing data (e.g., inferring subtotal from items) to prevent data loss.
- **Global Date Resolver**: Resolves ambiguous formats (DD/MM/YYYY vs MM/DD/YYYY) using regional hints.
- **Multi-Format Support**: Processes raw PDFs, high-res PNGs, and mobile JPGs using Multimodal AI (LLMs).
- **GST/VAT Ready**: Specialized logic for handling complex tax breakdowns.

---

## 🧪 Example

**Input**: `samples/sample_invoice_1.pdf`

**Output**:
```json
{
  "vendor_name": "ACME Industrial Solutions",
  "invoice_number": "INV-2024-889",
  "invoice_date": "2024-03-15",
  "currency": "USD",
  "subtotal": 1000.0,
  "tax_amount": 180.0,
  "total_amount": 1180.0,
  "validation_status": "Valid",
  "items": [
    { "description": "High-Performance Gear Case", "quantity": 2, "rate": 500.0, "total": 1000.0 }
  ]
}
```

---

## ⚙️ How to run

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Set your API Key**:
   ```bash
   export GEMINI_API_KEY="your-api-key-here"
   ```

3. **Parse a sample**:
   ```bash
   python main.py --file samples/sample_invoice_1.pdf
   ```

---

## 🧠 Use Cases & Positioning
- **Accounting Automation**: Clean data for QuickBooks/Xero/ERP imports.
- **AI Pipelines**: Acts as a safety layer for LLM-based data extraction.
- **Developer Tools**: Build faster by skipping the complex normalization logic.

**Built to support AI-powered accounting workflows and financial document automation.** This library is the open-source core of [LedgerGauge](https://github.com/aleem702/INV-EXTRACTOR), our mission to automate bookkeeping for global businesses.

---

## 📄 License
MIT. See [LICENSE](LICENSE) for details.
