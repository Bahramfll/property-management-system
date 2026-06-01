import json
from pathlib import Path

from models.seller import Seller
from models.property import Property, Villa, Apartment
from models.enums import PropertyStatus, UsageType


# ---------------- Paths ----------------

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# JSON storage file path
DATA_FILE = BASE_DIR / "data" / "properties.json"


# ---------------- Save Properties ----------------

def save_properties(properties):

    # Convert property objects to dictionaries
    property_data = [
        property_item.to_dict()
        for property_item in properties
    ]

    # Save data to JSON file
    with open(DATA_FILE, "w") as file:
        json.dump(property_data, file, indent=4)


# ---------------- Load Properties ----------------

def load_properties():

    try:
        # Load raw property data from JSON file
        with open(DATA_FILE, "r") as file:
            property_list = json.load(file)

    except FileNotFoundError:

        # First application run:
        # Create an empty storage file and continue
        with open(DATA_FILE, "w") as file:
            json.dump([], file, indent=4)

        return []

    except json.JSONDecodeError:

        # File exists but contains invalid JSON data
        raise ValueError(
            "properties.json is corrupted or contains invalid JSON."
        )

    # Loaded property objects
    loaded_properties = []

    for property_record in property_list:

        # Extract seller data
        seller_data = property_record["seller"]

        # Rebuild Seller object
        seller = Seller(
            name=seller_data["name"],
            phone=seller_data["phone"],
            address=seller_data["address"]
        )

        # Common fields shared by all property types
        common_data = dict(
            property_id=property_record["property_id"],
            area=property_record["area"],
            rooms=property_record["rooms"],
            address=property_record["address"],
            seller=seller,
            status=PropertyStatus(
                property_record["status"]
            ),
            usage_type=UsageType(
                property_record["usage_type"]
            )
        )

        # Rebuild Property object
        if property_record["type"] == "Property":

            loaded_properties.append(
                Property(**common_data)
            )

        # Rebuild Villa object
        elif property_record["type"] == "Villa":

            loaded_properties.append(
                Villa(
                    **common_data,
                    yard_area=property_record["yard_area"]
                )
            )

        # Rebuild Apartment object
        elif property_record["type"] == "Apartment":

            loaded_properties.append(
                Apartment(
                    **common_data,
                    floor_number=property_record["floor_number"],
                    elevator=property_record["elevator"]
                )
            )

        # Unknown property type
        else:

            raise ValueError(
                f"Unknown property type: "
                f"{property_record['type']}"
            )

    return loaded_properties