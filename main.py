# Creation Date: 26,05,2026 - 12:52:39 PM

from managers.property_manager import PropertyManager
from storage.json_handler import (
    save_properties,
    load_properties
)

from cli.display import display_properties
from cli.input_validation import (
    get_menu_choice,
    get_property_status,
    get_property_type,
)
from cli.property_prompts import (
    prompt_and_build_property
)


# ---------------- Show Menu ----------------

def show_menu():

    menu_items = [
        "Add Property",
        "Show Properties",
        "Search By Status",
        "Search By Type",
        "Save",
        "Exit"
    ]

    # Display menu items with numbering
    for index, item in enumerate(menu_items, 1):
        print(f"{index}. {item}")


# ---------------- Execute Menu Choice ----------------

def execute_menu_choice(menu_choice, manager):

    match menu_choice:

        # ---------------- Add Property ----------------

        case 1:

            try:
                property_obj = prompt_and_build_property()

                manager.add_property(property_obj)

                print("Property successfully added.")

            except ValueError as error:
                print(error)

            except Exception as error:
                print("Unexpected error occurred.")
                print(error)

        # ---------------- Show Properties ----------------

        case 2:

            property_list = manager.list_properties()

            display_properties(property_list)

        # ---------------- Search By Status ----------------

        case 3:

            property_status = get_property_status()

            results = manager.search_property_status(
                property_status
            )

            display_properties(results)

        # ---------------- Search By Type ----------------

        case 4:

            property_type = get_property_type()

            results = manager.search_property_type(
                property_type
            )

            display_properties(results)

        # ---------------- Save Properties ----------------

        case 5:

            try:
                save_properties(manager.properties)

                print("Properties saved successfully.")

            except Exception as error:

                print("Failed to save properties.")
                print(error)

        # ---------------- Exit ----------------

        case 6:
            pass


# ---------------- Main Function ----------------

def main():

    # Create property manager
    manager = PropertyManager()

    # Load saved properties
    try:
        manager.properties = load_properties()

    except ValueError as error:

        print(error)
        print("Starting with empty property list.")

        manager.properties = []

    # Main application loop
    while True:

        show_menu()

        user_input = get_menu_choice()

        # Exit application
        if user_input is None:
            break

        execute_menu_choice(
            user_input,
            manager
        )

        input("\nPress Enter to Continue...")


# ---------------- Main Condition ----------------

if __name__ == "__main__":
    main()