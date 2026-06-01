# ---------------- Display Properties ----------------

def display_properties(properties):

    # Check empty property list
    if not properties:
        print("No properties found.")
        return

    # Display each property
    for property_item in properties:
        print(property_item)