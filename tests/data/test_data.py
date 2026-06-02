"""Test data for Sol CRM automated tests."""
from dataclasses import dataclass
from datetime import datetime

@dataclass
class Lead:
    """Lead data model."""
    name: str
    company: str
    email: str
    phone: str
    budget: str
    stage: str = "Nuevo"
    notes: str = ""

# Sample leads for testing
SAMPLE_LEAD_1 = Lead(
    name="Juan García",
    company="TechCorp Spain",
    email="juan@techcorp.es",
    phone="+34 912 345 678",
    budget="15000",
    stage="Nuevo"
)

SAMPLE_LEAD_2 = Lead(
    name="María López",
    company="Innovate Solutions",
    email="maria@innovate.es",
    phone="+34 933 456 789",
    budget="25000",
    stage="Contactado",
    notes="Interesada en Q2"
)

SAMPLE_LEAD_3 = Lead(
    name="Carlos Díaz",
    company="Digital Networks",
    email="carlos@digital.es",
    phone="+34 944 567 890",
    budget="40000",
    stage="Propuesta"
)

SAMPLE_LEAD_4 = Lead(
    name="Ana Fernández",
    company="Global Ventures",
    email="ana@global.es",
    phone="+34 955 678 901",
    budget="60000",
    stage="Ganado"
)

SAMPLE_LEAD_5 = Lead(
    name="Roberto Martínez",
    company="StartUp Hub",
    email="roberto@startup.es",
    phone="+34 966 789 012",
    budget="12000",
    stage="Perdido",
    notes="Presupuesto insuficiente"
)

# List of all sample leads
ALL_SAMPLE_LEADS = [
    SAMPLE_LEAD_1,
    SAMPLE_LEAD_2,
    SAMPLE_LEAD_3,
    SAMPLE_LEAD_4,
    SAMPLE_LEAD_5
]

# Search keywords for testing
SEARCH_KEYWORDS = [
    "Juan",
    "TechCorp",
    "interesada",
    "@innovate.es",
    "15000"
]

# Invalid data for negative tests
INVALID_LEAD_DATA = {
    "empty_name": {"name": "", "company": "Test Co", "email": "test@test.com", "phone": "123", "budget": "1000"},
    "invalid_email": {"name": "Test", "company": "Test Co", "email": "invalid", "phone": "123", "budget": "1000"},
    "invalid_budget": {"name": "Test", "company": "Test Co", "email": "test@test.com", "phone": "123", "budget": "abc"},
}
