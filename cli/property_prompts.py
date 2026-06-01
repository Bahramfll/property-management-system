from models.property import Property, Villa, Apartment
from models.seller import Seller
from models.enums import PropertyStatus, UsageType

from cli.input_validation import (
    get_elevator_value,
    get_int_input,
    get_non_empty_string,
    get_phone_number,
    get_property_status,
    get_property_type,
    get_usage_type,
)


# ---------------- Base Property Data ----------------

def prompt_base_property_data():

    base_data = {
        "property_id": get_int_input("Property Id: "),
        "area": get_int_input("Area: "),
        "rooms": get_int_input("Rooms: "),
        "address": get_non_empty_string("Address: "),
        "status": PropertyStatus(
            get_property_status()
        ),
        "usage_type": UsageType(
            get_usage_type()
        ),
    }

    return base_data


# ---------------- Seller Data ----------------

def prompt_seller():

    print("Please Insert Seller Info")

    seller_obj = Seller(
        name=get_non_empty_string(
            "Seller Name: "
        ),
        phone=get_phone_number(),
        address=get_non_empty_string(
            "Seller Address: "
        )
    )

    return seller_obj


# ---------------- Property Creation ----------------

def prompt_and_build_property():

    property_type = get_property_type()

    base_data = prompt_base_property_data()

    if property_type == "villa":

        yard_area = get_int_input(
            "Yard Area: "
        )

    elif property_type == "apartment":

        floor_number = get_int_input(
            "Floor Number: "
        )

        elevator = get_elevator_value()

    seller_obj = prompt_seller()


# ---------------- Common Property Data ----------------

    common_data = {
        "property_id": base_data["property_id"],
        "area": base_data["area"],
        "rooms": base_data["rooms"],
        "address": base_data["address"],
        "status": base_data["status"],
        "usage_type": base_data["usage_type"],
        "seller": seller_obj,
    }

    if property_type == "property":

        property_obj = Property(
            **common_data
        )

    elif property_type == "villa":

        property_obj = Villa(
            **common_data,
            yard_area=yard_area,
        )

    elif property_type == "apartment":

        property_obj = Apartment(
            **common_data,
            floor_number=floor_number,
            elevator=elevator,
        )

    return property_obj