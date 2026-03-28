# 📑 Invoice Parser CORE

**The Forensic Audit Layer for AI-Driven Accounting.**

`invoice-parser-core` is a lightweight, professional-grade engine designed to solve the "last mile" problem of AI invoice extraction: **data integrity**.

While LLMs are excellent at reading text, they often struggle with precision in financial calculations, inconsistent date formats, and currency normalization. This library provides a specialized **Forensic Audit** layer that validates LLM output using deterministic financial rules.

---

## 🔥 Key Features

- **Multimodal AI Extraction**: Leverage Gemini/Claude to extract data from raw PDFs and Images (PNG/JPG).
- **Forensic Math Audit**: Automatically verifies `Subtotal + Tax = Grand Total`. Detects rounding errors and extraction hallucinations.
- **Intelligent Inference**: Can reconstruct missing subtotals or tax amounts based on line-item context.
- **Global Date Resolver**: Standardizes messy OCR dates (e.g., `05-Jun-22`, `12/01/2024`) into ISO `YYYY-MM-DD` while detecting ambiguity.
- **Currency Normalization**: Maps symbols and local codes (`₹`, `$`, `SR`) to ISO 4217 standards.

---

## 🚀 Quick Start

### 1. Installation
```bash
pip install -r requirements.txt
```

### 2. Set your API Key
```bash
export GEMINI_API_KEY="your-api-key-here"
```

### 3. Parse an Invoice
```bash
python main.py --file examples/sample_invoice.pdf
```

---

## 🛠 Project Structure

- `invoice_parser/client.py`: The multimodal LLM interface.
- `invoice_parser/audit.py`: The core financial validation and normalization brain.
- `main.py`: CLI entry point for processing documents.

---

## 💡 Why this exists?

Most AI parsers just return raw JSON. In accounting, "close enough" is not good enough. **Invoice Parser CORE** ensures that every document fits a strict financial schema before it hits your ledger.

Built by the team behind [LedgerGauge](https://github.com/aleem702/INV-EXTRACTOR), this core library is our contribution to the open-source accounting automation ecosystem.

---

## 📄 License

MIT. See [LICENSE](LICENSE) for details.
