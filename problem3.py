"""
Problem 3: Mini Contact Manager
Build a simple contact manager using lists and dictionaries.
Practice combining data structures and writing functions.
"""
# contact (singular) is a dictionary describing one person
# contacts (plural) is a list of those dictionaries

def create_contact(name, phone, email=""):
    contact = {

    "name" : name,
    "phone" : phone, 
    "email" : email
    }

    return contact

    """
    Create a contact dictionary.

    Args:
        name (str): Contact name
        phone (str): Contact phone number
        email (str): Contact email (optional)

    Returns:
        dict: Contact dictionary with keys 'name', 'phone', 'email'

    Example:
        >>> create_contact("Alice", "555-0001", "alice@email.com")
        {'name': 'Alice', 'phone': '555-0001', 'email': 'alice@email.com'}
    """
    # TODO: Implement this function
    # Return a dictionary with the contact information
    pass


def add_contact(contacts, name, phone, email=""):

    contact = create_contact(name, phone, email)
    contacts.append(contact)

    return contact

    """
    Add a new contact to the contacts list.

    Args:
        contacts (list): List of contact dictionaries
        name (str): Contact name
        phone (str): Contact phone
        email (str): Contact email (optional)

    Returns:
        dict: The newly created contact

    Example:
        >>> contacts = []
        >>> add_contact(contacts, "Alice", "555-0001")
        {'name': 'Alice', 'phone': '555-0001', 'email': ''}
        >>> len(contacts)
        1
    """
    # TODO: Implement this function
    # Steps:
    # 1. Create a contact using create_contact()
    # 2. Add it to the contacts list
    # 3. Return the contact
    pass


def find_contact_by_name(contacts, name):

    target = name.lower()

    for c in contacts:
        if c.get("name", "").lower() == target : #afely gets the contact’s name; if "name" is missing, use "" so it won’t crash
            return c
        else:
            return None
    
    
    """
    Find a contact by name (case-insensitive).

    Args:
        contacts (list): List of contact dictionaries
        name (str): Name to search for

    Returns:
        dict or None: The contact if found, None otherwise

    Example:
        >>> contacts = [{'name': 'Alice', 'phone': '555-0001', 'email': ''}]
        >>> find_contact_by_name(contacts, 'alice')
        {'name': 'Alice', 'phone': '555-0001', 'email': ''}
    """
    # TODO: Implement this function
    # Loop through contacts and compare names (case-insensitive)
    # Hint: Use .lower() for case-insensitive comparison
    pass


def search_contacts(contacts, search_term):

    term = str(search_term).lower()

    results = [] #empty list to collect all matching contacts

    for c in contacts:
        name = c.get("name", "").lower() #empty string if contacts name is missing
        phone = c.get("phone", "").lower()

        if term in name or term in phone:
            results.append(c)

    return results
    """
    Search for contacts by name or phone (partial match).

    Args:
        contacts (list): List of contact dictionaries
        search_term (str): Term to search for

    Returns:
        list: List of matching contacts

    Example:
        >>> contacts = [
        ...     {'name': 'Alice Smith', 'phone': '555-0001', 'email': ''},
        ...     {'name': 'Bob Jones', 'phone': '555-0002', 'email': ''}
        ... ]
        >>> search_contacts(contacts, 'alice')
        [{'name': 'Alice Smith', 'phone': '555-0001', 'email': ''}]
    """
    # TODO: Implement this function
    # Find contacts where search_term appears in name OR phone
    # Use .lower() for case-insensitive search
    # Hint: Use 'in' operator to check if search_term is in the string
    pass


def delete_contact(contacts, name):

    target = name.lower()

    for index, c in enumerate(contacts): #loop over list of contatcs, c current contact dictionary
        if c.get("name", "").lower() == target : # get the contact’s name ("" if missing), lowercase it, and compare to the target.If equal → we found the contact to delete
            contacts.pop(index) # remove contact by index from the list
            return True 
         
    return False #no match, failure

    """ 
    Delete a contact by name.

    Args:
        contacts (list): List of contact dictionaries
        name (str): Name of contact to delete

    Returns:
        bool: True if contact was deleted, False if not found

    Example:
        >>> contacts = [{'name': 'Alice', 'phone': '555-0001', 'email': ''}]
        >>> delete_contact(contacts, 'Alice')
        True
        >>> len(contacts)
        0
    """
    # TODO: Implement this function
    # Find the contact and remove it from the list
    # Return True if found and deleted, False otherwise
    # Hint: Use enumerate() to get index, then use .pop() to remove
    pass


def count_contacts_with_email(contacts):

    count = 0

    for contact in contacts:
        if "email" in contact and contact ["email"] != "" : 
            count += 1

    return count

    # chat : return sum(1 for c in contacts if c.get("email", "").strip() != "")

    """
    Count how many contacts have an email address.

    Args:
        contacts (list): List of contact dictionaries

    Returns:
        int: Number of contacts with non-empty email

    Example:
        >>> contacts = [
        ...     {'name': 'Alice', 'phone': '555-0001', 'email': 'alice@email.com'},
        ...     {'name': 'Bob', 'phone': '555-0002', 'email': ''}
        ... ]
        >>> count_contacts_with_email(contacts)
        1
    """
    # TODO: Implement this function
    # Count contacts where email is not empty
    pass


def get_all_phone_numbers(contacts):

    phones= []

    for contact in contacts:
        if "phone" in contact:
            phones.append(contact["phone"])
        
        else:
            phone.append("")

    return phones

    # chat : return [c.get("phone", "") for c in contacts]
    """
    Extract all phone numbers from contacts.

    Args:
        contacts (list): List of contact dictionaries

    Returns:
        list: List of phone numbers

    Example:
        >>> contacts = [
        ...     {'name': 'Alice', 'phone': '555-0001', 'email': ''},
        ...     {'name': 'Bob', 'phone': '555-0002', 'email': ''}
        ... ]
        >>> get_all_phone_numbers(contacts)
        ['555-0001', '555-0002']
    """
    # TODO: Implement this function
    # Extract phone number from each contact
    # Hint: Use list comprehension or a loop
    pass


def sort_contacts_by_name(contacts):

    contacts_copy = list(contacts)
    
    def name_key(contact):

        if "name" in contact and isinstance(contact["name"], str) :
            return contact["name"].lower()

        else:
            return ""

    contacts_copy.sort(key=name_key)
    return contacts_copy

    #chat: return sorted(contacts, key=lambda c: c.get("name", "").lower())
    """
    Return a new list of contacts sorted alphabetically by name.

    Args:
        contacts (list): List of contact dictionaries

    Returns:
        list: New list sorted by name

    Example:
        >>> contacts = [
        ...     {'name': 'Charlie', 'phone': '555-0003', 'email': ''},
        ...     {'name': 'Alice', 'phone': '555-0001', 'email': ''}
        ... ]
        >>> sorted_contacts = sort_contacts_by_name(contacts)
        >>> [c['name'] for c in sorted_contacts]
        ['Alice', 'Charlie']
    """
    # TODO: Implement this function
    # Use sorted() with a key function
    # Hint: sorted(contacts, key=lambda c: c['name'])
    pass


def contact_exists(contacts, name):

    target = name.lower()

    for contact in contacts: #go through each contact dict
        contact_name = contact.get("name", "") #looks inside dict contact for key "name", eg if "name" exists alice, assign it to contact_name

        if contact_name.lower() == target:
            return True
    return False

    # chat : return find_contact_by_name(contacts, name) is not None

    """
    Check if a contact with the given name exists.

    Args:
        contacts (list): List of contact dictionaries
        name (str): Name to check

    Returns:
        bool: True if contact exists, False otherwise
    """
    # TODO: Implement this function
    # Use find_contact_by_name and check if result is not None
    pass


# Test cases
if __name__ == "__main__":
    print("Testing Mini Contact Manager...")
    print("-" * 50)

    # Create test contacts list
    contacts = []

    # Test 1: create_contact
    print("Test 1: create_contact")
    contact = create_contact("Alice", "555-0001", "alice@email.com")
    print(f"Created: {contact}")
    assert contact == {'name': 'Alice', 'phone': '555-0001', 'email': 'alice@email.com'}
    print("✓ Passed\n")

    # Test 2: add_contact
    print("Test 2: add_contact")
    add_contact(contacts, "Alice", "555-0001", "alice@email.com")
    add_contact(contacts, "Bob", "555-0002")
    add_contact(contacts, "Charlie", "555-0003", "charlie@email.com")
    print(f"Added 3 contacts. Total: {len(contacts)}")
    assert len(contacts) == 3
    print("✓ Passed\n")

    # Test 3: find_contact_by_name
    print("Test 3: find_contact_by_name")
    found = find_contact_by_name(contacts, "alice")  # Case-insensitive
    print(f"Found: {found}")
    assert found is not None and found['name'] == 'Alice'
    print("✓ Passed\n")

    # Test 4: search_contacts
    print("Test 4: search_contacts")
    results = search_contacts(contacts, "555-000")
    print(f"Search '555-000' found {len(results)} contacts")
    assert len(results) == 3  # All have 555-000 in phone
    print("✓ Passed\n")

    # Test 5: count_contacts_with_email
    print("Test 5: count_contacts_with_email")
    count = count_contacts_with_email(contacts)
    print(f"Contacts with email: {count}")
    assert count == 2  # Alice and Charlie have emails
    print("✓ Passed\n")

    # Test 6: get_all_phone_numbers
    print("Test 6: get_all_phone_numbers")
    phones = get_all_phone_numbers(contacts)
    print(f"Phone numbers: {phones}")
    assert phones == ['555-0001', '555-0002', '555-0003']
    print("✓ Passed\n")

    # Test 7: sort_contacts_by_name
    print("Test 7: sort_contacts_by_name")
    sorted_contacts = sort_contacts_by_name(contacts)
    names = [c['name'] for c in sorted_contacts]
    print(f"Sorted names: {names}")
    assert names == ['Alice', 'Bob', 'Charlie']
    print("✓ Passed\n")

    # Test 8: contact_exists
    print("Test 8: contact_exists")
    assert contact_exists(contacts, "Alice") == True
    assert contact_exists(contacts, "David") == False
    print("✓ Passed\n")

    # Test 9: delete_contact
    print("Test 9: delete_contact")
    deleted = delete_contact(contacts, "Bob")
    print(f"Deleted Bob: {deleted}, Remaining: {len(contacts)}")
    assert deleted == True and len(contacts) == 2
    print("✓ Passed\n")

    print("=" * 50)
    print("All tests passed! Great work on the contact manager!")
