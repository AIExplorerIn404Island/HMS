"""
Routes package initialization
Imports and exports all blueprints
"""

# Import blueprints
from routes.auth import auth_bp
from routes.dashboard import dashboard_bp

# Other blueprints (will be imported when needed)
try:
    from routes.patient import patient_bp
except ImportError:
    patient_bp = None

try:
    from routes.doctor import doctor_bp
except ImportError:
    doctor_bp = None

try:
    from routes.appointment import appointment_bp
except ImportError:
    appointment_bp = None

try:
    from routes.billing import billing_bp
except ImportError:
    billing_bp = None

try:
    from routes.pharmacy import pharmacy_bp
except ImportError:
    pharmacy_bp = None

try:
    from routes.lab import lab_bp
except ImportError:
    lab_bp = None

try:
    from routes.triage import triage_bp
except ImportError:
    triage_bp = None


def get_blueprints():
    """Return list of blueprints, excluding None values"""
    blueprints = [
        auth_bp,
        dashboard_bp,
        patient_bp,
        doctor_bp,
        appointment_bp,
        billing_bp,
        pharmacy_bp,
        lab_bp,
        triage_bp
    ]
    return [bp for bp in blueprints if bp is not None]
