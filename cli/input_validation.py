# ---------------- Validation Constants ----------------

VALID_STATUS = {
    "sold",
    "available",
    "rented",
}

VALID_PROPERTY_TYPES = {
    "property",
    "villa",
    "apartment",
}

VALID_USAGE_TYPES = {
    "residential",
    "commercial",
    "office",
}


# ---------------- Menu Validation ----------------

def get_menu_choice():

    while True:

        # Get user input
        user_input = input(
            "Input number between 1 and 5, or 6 to exit:\n"
        )

        # Exit application
        if user_input == "6":
            return None

        # Validate numeric input
        if not user_input.isdigit():
            print("Please enter a valid number.")
            continue

        menu_choice = int(user_input)

        # Validate menu range
        if not 1 <= menu_choice <= 6:
            print("Please enter a number between 1 and 6.")
            continue

        return menu_choice


# ---------------- Integer Validation ----------------

def get_int_input(message):

    while True:

        # Get user input
        user_input = input(message)

        # Accept only positive integers
        if user_input.isdigit() and int(user_input) > 0:
            return int(user_input)

        print(
            "Please enter a positive integer greater than zero."
        )


# ---------------- Property Type Validation ----------------

def get_property_type():

    while True:

        # Get property type from user
        property_type = input(
            "Property Type "
            "(property, villa, apartment): "
        ).strip().lower()

        # Validate property type
        if property_type in VALID_PROPERTY_TYPES:
            return property_type

        print(
            "Invalid property type. "
            "Please enter property, villa, or apartment."
        )


# ---------------- Property Status Validation ----------------

def get_property_status():

    while True:

        # Get property status from user
        property_status = input(
            "Insert property status "
            "(available, sold, rented): "
        ).strip().lower()

        # Validate property status
        if property_status in VALID_STATUS:
            return property_status

        print(
            "Invalid status. "
            "Please enter available, sold, or rented."
        )


# ---------------- Usage Type Validation ----------------

def get_usage_type():

    while True:

        # Get usage type from user
        usage_type = input(
            "Insert usage type "
            "(residential, commercial, office): "
        ).strip().lower()

        # Validate usage type
        if usage_type in VALID_USAGE_TYPES:
            return usage_type

        print(
            "Invalid usage type. "
            "Please enter residential, commercial, or office."
        )


# ---------------- String Validation ----------------

def get_non_empty_string(message):

    while True:

        # Get user input
        user_input = input(message).strip()

        # Validate non-empty string
        if user_input:
            return user_input

        print("This field cannot be empty.")


# ---------------- Phone Number Validation ----------------

def get_phone_number():

    while True:

        # Get phone number from user
        phone = input("Seller Phone: ").strip()

        # Validate phone number format
        if phone.isdigit() and len(phone) == 11:
            return phone

        print(
            "Phone number must contain exactly 11 digits."
        )


# ---------------- Elevator Validation ----------------

def get_elevator_value():

    while True:

        # Get elevator value from user
        elevator = input(
            "Elevator (yes/no): "
        ).strip().lower()

        # Validate elevator value
        if elevator in {"yes", "no"}:
            return elevator == "yes"

        print("Please enter yes or no.")