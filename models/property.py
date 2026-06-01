from models.enums import UsageType, PropertyStatus
from models.seller import Seller


# ---------------- Base Property Class ----------------

class Property:

    def __init__(
        self,
        property_id,
        area,
        rooms,
        address,
        seller,
        status,
        usage_type
    ):

        self.property_id = property_id
        self.area = area
        self.rooms = rooms
        self.address = address

        self.usage_type = usage_type
        self.status = status

        self.seller = seller

    # ---------------- String Representation ----------------

    def __str__(self):

        return (
            f"ID: {self.property_id} | "
            f"Area: {self.area} | "
            f"Rooms: {self.rooms} | "
            f"Status: {self.status.value} | "
            f"Usage: {self.usage_type.value}"
        )

    def __repr__(self):
        return self.__str__()

    # ---------------- Serialization ----------------

    def to_dict(self):

        return {
            "type": self.__class__.__name__,
            "property_id": self.property_id,
            "area": self.area,
            "rooms": self.rooms,
            "address": self.address,
            "seller": self.seller.to_dict(),
            "status": self.status.value,
            "usage_type": self.usage_type.value,
        }

    # ---------------- Property ID Validation ----------------

    @property
    def property_id(self):
        return self._property_id

    @property_id.setter
    def property_id(self, property_id):

        if not isinstance(property_id, int):
            raise TypeError(
                "Property ID must be integer"
            )

        if property_id <= 0:
            raise ValueError(
                "Property ID must be greater than zero"
            )

        self._property_id = property_id

    # ---------------- Area Validation ----------------

    @property
    def area(self):
        return self._area

    @area.setter
    def area(self, area):

        if not isinstance(area, int):
            raise TypeError(
                "Area must be integer"
            )

        if area <= 0:
            raise ValueError(
                "Area must be greater than zero"
            )

        self._area = area

    # ---------------- Rooms Validation ----------------

    @property
    def rooms(self):
        return self._rooms

    @rooms.setter
    def rooms(self, rooms):

        if not isinstance(rooms, int):
            raise TypeError(
                "Rooms must be integer"
            )

        if not 1 <= rooms <= 6:
            raise ValueError(
                "Rooms must be between 1 and 6"
            )

        self._rooms = rooms

    # ---------------- Address Validation ----------------

    @property
    def address(self):
        return self._address

    @address.setter
    def address(self, address):

        if not isinstance(address, str):
            raise TypeError(
                "Address must be string"
            )

        if not address.strip():
            raise ValueError(
                "Address cannot be empty"
            )

        self._address = address.strip()

    # ---------------- Seller Validation ----------------

    @property
    def seller(self):
        return self._seller

    @seller.setter
    def seller(self, seller):

        if seller is None:
            raise ValueError(
                "Seller cannot be empty"
            )

        if not isinstance(seller, Seller):
            raise TypeError(
                "Seller must be a Seller object"
            )

        self._seller = seller

    # ---------------- Status Validation ----------------

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, status):

        if not isinstance(status, PropertyStatus):
            raise TypeError(
                "Invalid property status"
            )

        self._status = status

    # ---------------- Usage Type Validation ----------------

    @property
    def usage_type(self):
        return self._usage_type

    @usage_type.setter
    def usage_type(self, usage_type):

        if not isinstance(
            usage_type,
            UsageType
        ):
            raise ValueError(
                "Invalid usage type"
            )

        self._usage_type = usage_type


# ---------------- Villa Property ----------------

class Villa(Property):

    def __init__(
        self,
        property_id,
        area,
        rooms,
        address,
        seller,
        status,
        usage_type,
        yard_area
    ):

        self.yard_area = yard_area

        super().__init__(
            property_id,
            area,
            rooms,
            address,
            seller,
            status,
            usage_type
        )

    # ---------------- Yard Area Validation ----------------

    @property
    def yard_area(self):
        return self._yard_area

    @yard_area.setter
    def yard_area(self, yard_area):

        if not isinstance(
            yard_area,
            int
        ):
            raise TypeError(
                "Yard area must be integer"
            )

        if yard_area <= 0:
            raise ValueError(
                "Yard area must be greater than zero"
            )

        self._yard_area = yard_area

    # ---------------- Usage Type Validation ----------------

    @Property.usage_type.setter
    def usage_type(
        self,
        usage_type
    ):

        if (
            usage_type
            == UsageType.COMMERCIAL
        ):
            raise ValueError(
                "Villa cannot be commercial"
            )

        Property.usage_type.fset(
            self,
            usage_type
        )

    # ---------------- Serialization ----------------

    def to_dict(self):

        data = super().to_dict()

        data["yard_area"] = self.yard_area

        return data


# ---------------- Apartment Property ----------------

class Apartment(Property):

    def __init__(
        self,
        property_id,
        area,
        rooms,
        address,
        seller,
        status,
        usage_type,
        floor_number,
        elevator
    ):

        super().__init__(
            property_id,
            area,
            rooms,
            address,
            seller,
            status,
            usage_type
        )

        self.floor_number = floor_number
        self.elevator = elevator

    # ---------------- Floor Number Validation ----------------

    @property
    def floor_number(self):
        return self._floor_number

    @floor_number.setter
    def floor_number(
        self,
        floor_number
    ):

        if not isinstance(
            floor_number,
            int
        ):
            raise TypeError(
                "Floor number must be integer"
            )

        if floor_number < 0:
            raise ValueError(
                "Floor number cannot be negative"
            )

        self._floor_number = floor_number

    # ---------------- Elevator Validation ----------------

    @property
    def elevator(self):
        return self._elevator

    @elevator.setter
    def elevator(self, elevator):

        if not isinstance(
            elevator,
            bool
        ):
            raise TypeError(
                "Elevator must be True or False"
            )

        self._elevator = elevator

    # ---------------- Serialization ----------------

    def to_dict(self):

        data = super().to_dict()

        data["floor_number"] = self.floor_number
        data["elevator"] = self.elevator

        return data