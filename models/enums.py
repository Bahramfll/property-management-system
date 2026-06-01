from enum import Enum


# ---------------- Property Status ----------------

class PropertyStatus(Enum):

    AVAILABLE = "available"
    SOLD = "sold"
    RENTED = "rented"


# ---------------- Property Usage Types ----------------

class UsageType(Enum):

    RESIDENTIAL = "residential"
    COMMERCIAL = "commercial"
    OFFICE = "office"


# ---------------- User Roles ----------------

class UserRole(Enum):

    ADMIN = "admin"
    SELLER = "seller"
    CUSTOMER = "customer"