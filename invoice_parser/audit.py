import re
from decimal import Decimal
import dateutil.parser

def parse_date(date_val, dayfirst=True):
    """
    Standardizes messy AI output into YYYY-MM-DD.
    dayfirst: If True, prioritizes DD/MM/YYYY. If False, MM/DD/YYYY.
    Returns: (standardized_date, is_ambiguous, raw_text)
    """
    if not date_val:
        return None, False, None
        
    raw_text = str(date_val).strip()
    is_ambiguous = False
    
    # AMBIGUITY DETECTION: Check for numeric formats like 01/02/1999
    # If both day and month segments are <= 12 and different, it's ambiguous.
    numeric_parts = re.findall(r'(\d{1,2})[/\-\.](\d{1,2})[/\-\.](\d{2,4})', raw_text)
    if numeric_parts:
        p1, p2, p3 = numeric_parts[0]
        v1, v2 = int(p1), int(p2)
        if v1 <= 12 and v2 <= 12 and v1 != v2:
            is_ambiguous = True

    try:
        # If it's already a date object, return it
        if hasattr(date_val, 'strftime'):
            return date_val.strftime('%Y-%m-%d'), False, raw_text
            
        # Strip non-date characters
        date_str = re.sub(r'[^\d\-/\.a-zA-Z\s,]', '', raw_text)
        
        if not date_str:
            return None, False, raw_text

        # Try both Global and US formats if fuzzy parsing fails
        try:
            parsed_dt = dateutil.parser.parse(date_str, fuzzy=True, dayfirst=dayfirst)
            return parsed_dt.strftime('%Y-%m-%d'), is_ambiguous, raw_text
        except:
            # Fallback: Swap dayfirst
            parsed_dt = dateutil.parser.parse(date_str, fuzzy=True, dayfirst=not dayfirst)
            return parsed_dt.strftime('%Y-%m-%d'), is_ambiguous, raw_text
    except:
        return None, is_ambiguous, raw_text

def normalize_currency(curr_val):
    """
    Standardize currency to ISO 4217 codes.
    """
    if not curr_val:
        return 'USD'
    
    mapping = {
        '$': 'USD', '€': 'EUR', '£': 'GBP', '₹': 'INR',
        'SR': 'SAR', 'SAR': 'SAR', 'AED': 'AED', 'QAR': 'QAR'
    }
    
    val = str(curr_val).strip().upper()
    if val in mapping: return mapping[val]
    
    for symbol, code in mapping.items():
        if symbol in val: return code
            
    return val

def validate_and_audit(data):
    """
    Perform financial audit on extracted data.
    Ensures data integrity and normalizes types.
    """
    if not isinstance(data, dict):
        return data

    invoices = data.get('invoices', [])
    processed_invoices = []

    for inv_data in invoices:
        inv_audit = inv_data.copy()
        notes = []
        
        # 1. Normalization & Type Conversion
        totals = inv_audit.get('invoice_totals', {}) or {}
        
        subtotal = Decimal(str(totals.get('subtotal') or 0.0))
        tax = Decimal(str(inv_audit.get('tax_amount') or totals.get('tax_amount') or 0.0))
        total = Decimal(str(totals.get('grand_total') or inv_audit.get('total_amount') or 0.0))
        
        inv_audit['subtotal'] = float(subtotal)
        inv_audit['tax_amount'] = float(tax)
        inv_audit['total_amount'] = float(total)
        
        # 2. Contextual Normalization
        currency = normalize_currency(inv_audit.get('currency'))
        inv_audit['currency'] = currency
        
        # Resolve locale
        country_hint = (inv_audit.get('country_hint') or '').upper()
        day_first_mode = not (country_hint == 'US' or currency == 'USD')
        
        # Date Standardization
        std_date, is_ambig, parsed_raw = parse_date(inv_audit.get('invoice_date'), dayfirst=day_first_mode)
        inv_audit['invoice_date'] = std_date
        inv_audit['is_date_ambiguous'] = is_ambig
        if not inv_audit.get('raw_date_string'):
            inv_audit['raw_date_string'] = parsed_raw
        
        # 3. Math Audit
        validation_status = 'Valid'
        validation_error = None
        
        # Heuristic: If subtotal is missing but total is present, infer it from items if possible
        if subtotal == 0 and total > 0:
            item_sum = Decimal('0.0')
            for item in inv_audit.get('items', []):
                item_sum += Decimal(str(item.get('total') or 0.0))
            
            if item_sum > 0:
                subtotal = item_sum
                inv_audit['subtotal'] = float(subtotal)
                notes.append(f"Inferred subtotal ({float(subtotal)}) from items.")
            elif tax == 0:
                subtotal = total
                inv_audit['subtotal'] = float(subtotal)
                notes.append(f"Inferred subtotal from total.")
        
        if subtotal > 0 or tax > 0:
            diff = abs((subtotal + tax) - total)
            if diff > Decimal('0.05'):
                if diff < Decimal('1.00'):
                    validation_status = 'Warning'
                    validation_error = f"Rounding: Small discrepancy ({float(diff)}) found."
                else:
                    validation_status = 'Error'
                    validation_error = f"Math Mismatch: {float(subtotal)} + {float(tax)} != {float(total)}"
            
        inv_audit['validation_note'] = " | ".join(notes) if notes else None
        inv_audit['validation_status'] = validation_status
        inv_audit['validation_error'] = validation_error
        processed_invoices.append(inv_audit)

    data['invoices'] = processed_invoices
    return data
