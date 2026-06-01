# Property Management System

A console-based Property Management System built with Python using Object-Oriented Programming (OOP) principles.

This application allows users to manage properties, sellers, and property status while persisting data through JSON storage.

---

## Features

### Property Management

* Add Property
* Add Villa
* Add Apartment
* Unique Property ID validation
* Property status management

### Search

#### Search by Status

* Available
* Sold
* Rented

#### Search by Type

* Property
* Villa
* Apartment

### Data Persistence

* Save properties to JSON
* Load properties from JSON
* Automatic object reconstruction from saved data

### Input Validation

* Integer validation
* Property type validation
* Property status validation
* Usage type validation
* Phone number validation
* Empty string validation

---

## Project Structure

```text
State/
│
├── cli/
│   ├── display.py
│   ├── input_validation.py
│   └── property_prompts.py
│
├── managers/
│   └── property_manager.py
│
├── models/
│   ├── property.py
│   ├── seller.py
│   └── enums.py
│
├── storage/
│   └── json_handler.py
│
├── data/
│   └── properties.json
│
└── main.py
```

---

## Technologies Used

* Python 3
* Object-Oriented Programming (OOP)
* Inheritance
* Encapsulation
* Property Decorators
* Enums
* JSON Serialization
* File Handling

---

## Property Types

### Property

Base property model.

### Villa

Extends Property with:

* Yard Area

### Apartment

Extends Property with:

* Floor Number
* Elevator

---

## Sample Usage

```text
1. Add Property
2. Show Properties
3. Search By Status
4. Search By Type
5. Save
6. Exit
```

---

## Run Project

```bash
python main.py
```

---

## Future Improvements

* Update Property Information
* Delete Property
* SQLite Database Support
* User Authentication
* Graphical User Interface (GUI)

---

## Author

Created as a Python OOP practice project focused on software design, validation, data persistence, and project organization.
