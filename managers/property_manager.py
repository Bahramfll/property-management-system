from models.enums import PropertyStatus
from models.property import Property, Villa, Apartment


class PropertyManager:

    def __init__(self):

        # List for storing property objects
        self.properties = []

    # ---------------- ADD PROPERTY ----------------

    def add_property(self, new_property):

        # Validate object type
        if not isinstance(new_property, Property):
            raise TypeError("Invalid property object")

        # Check property ID uniqueness
        for item in self.properties:

            if new_property.property_id == item.property_id:
                raise ValueError("Property ID must be unique")

        # Add property to collection
        self.properties.append(new_property)
        

    # ---------------- SOLD PROPERTY ----------------

    def mark_as_sold(self, property_id):

        # Search property by ID
        item = self.search_property(property_id)

        # Update status if property exists
        if item is not None:

            item.status = PropertyStatus.SOLD

            return item

        # Property not found
        return None

    # ---------------- SEARCH ----------------

    # ---------------- Search by ID

    def search_property(self, property_id):

        # Search property collection
        for item in self.properties:

            if item.property_id == property_id:
                return item

        # Property not found
        return None

    # ---------------- Search by Status

    def search_property_status(self, target_status):

        # Build valid status values from enum
        valid_status = [
            status.value for status in PropertyStatus
        ]

        # Validate input type
        if not isinstance(target_status, str):
            raise TypeError("Invalid type")

        # Normalize user input
        target_status = target_status.casefold()

        # Validate status value
        if target_status in valid_status:

            # Store matched properties
            matched_properties = []

            # Convert string to enum object
            target_status = PropertyStatus(target_status)

            # Filter properties by status
            for item in self.properties:

                if item.status == target_status:
                    matched_properties.append(item)

            return matched_properties

        # Invalid status value
        raise ValueError("Invalid property status.")

    # ---------------- Search by Type

    def search_property_type(self, target_class):

        # Store matched properties
        matched_properties = []

        # Map user input to actual classes
        property_types = {
            "villa": Villa,
            "apartment": Apartment,
            "property": Property
        }

        # Validate input type
        if not isinstance(target_class, str):
            raise TypeError("Invalid type")

        # Normalize user input
        target_class = target_class.casefold()

        # Validate property type
        if target_class not in property_types:
            raise ValueError("Invalid property type.")

        # Convert string input to class object
        target_class = property_types[target_class]

        # Filter properties by class type
        for item in self.properties:

            if isinstance(item, target_class):
                matched_properties.append(item)

        return matched_properties

    # ---------------- UPDATE ----------------

    def update_property(
        self,
        property_id,
        field,
        new_value
    ):

        # Fields allowed to be updated
        allowed_fields = [
            "area",
            "rooms",
            "address",
            "status"
        ]

        # Validate field type
        if not isinstance(field, str):
            raise TypeError("Field must be a string")

        # Normalize field name
        field = field.casefold()

        # Validate field name
        if field not in allowed_fields:
            raise ValueError("Field is not defined")

        # Search property by ID
        item = self.search_property(property_id)

        # Update property if found
        if item is not None:

            # Setter validation will run automatically
            setattr(item, field, new_value)

            return item

        # Property not found
        return None

    # ---------------- SHOW ----------------

    def list_properties(self):

        # List for storing properties
        show_property = []

        # Copy properties into new list
        for item in self.properties:
            show_property.append(item)

        # Return property list
        return show_property