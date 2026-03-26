import pytest
from src.invoice import Invoice, InvoiceState

def test_dispute_invoice_funded():
    invoice = Invoice(InvoiceState.FUNDED)
    result = invoice.dispute_invoice()
    assert result == "Invoice disputed successfully"
    assert invoice.state == "disputed"

def test_dispute_invoice_delivered():
    invoice = Invoice(InvoiceState.DELIVERED)
    result = invoice.dispute_invoice()
    assert result == "Invoice disputed successfully"
    assert invoice.state == "disputed"

def test_dispute_invoice_pending():
    invoice = Invoice(InvoiceState.PENDING)
    result = invoice.dispute_invoice()
    assert result == "Error: Cannot dispute pending invoice"
    assert invoice.state == InvoiceState.PENDING.value  # State unchanged

