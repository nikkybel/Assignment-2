from enum import Enum

class InvoiceState(Enum):
    PENDING = "pending"
    FUNDED = "funded"
    DELIVERED = "delivered"

class Invoice:
    def __init__(self, state: InvoiceState):
        self.state = state

    def dispute_invoice(self) -> str:
        \"\"\"Dispute the invoice. Returns success message or error.\"\"\"
        if self.state == InvoiceState.PENDING:
            return "Error: Cannot dispute pending invoice"
        elif self.state in (InvoiceState.FUNDED, InvoiceState.DELIVERED):
            self.state = InvoiceState("disputed")  # Assume disputed state
            return "Invoice disputed successfully"
        return "Error: Invalid state"

