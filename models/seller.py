class Seller:
    def __init__(self, name, phone, address):
        self.name = name
        self.phone = phone
        self.address = address


# ---------------- Phone Validation ----------------

    @property
    def phone(self):
        return self._phone
    
    @phone.setter
    def phone(self, phone):

        if not isinstance(phone, str):
            raise TypeError("Phone must be string")

        if not phone.isdigit() or len(phone) != 11:
            raise ValueError("Phone number is not valid")
        
        self._phone = phone


# ---------------- Name Validation ----------------

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, name):
        
        if not isinstance(name, str):
            raise TypeError("Name must be string")

        if not name.strip():
            raise ValueError("Name cannot be empty")
            
        self._name = name.strip()


# ---------------- Address Validation ----------------

    @property
    def address(self):
        return self._address

    @address.setter
    def address(self, address):

        if not isinstance(address, str):
            raise TypeError("Address must be string")

        if not address.strip():
            raise ValueError("Address cannot be empty")

        self._address = address.strip()


    def __str__(self):
        return (
            f"Seller: {self.name} | "
            f"Phone: {self.phone} | "
            f"Address: {self.address}"
        )
        

# ---------------- Serialization Seller ----------------

    def to_dict(self):
        return {
            "name" : self.name,
            "phone" : self.phone,
            "address" : self.address
        }