# =============================================================================================================================================================================== #
# =============================================================================================================================================================================== #

#Modify the view_reservations function so that it processes the all_reservations parameter as a dictionary. The reservations can be listed in any order. Include the reservation ID in the output as shown here:


#Modify the save_reservations function so that it processes the all_reservations parameter as a dictionary instead of a list. The reservations can be written in any order. The data written to the file should be the same as in Project 2, except that each line will begin with the reservation ID:


#Modify the load_reservations function so that it takes into account that each line of the stored reservations begins with the reservation ID and that the function should return a new dictionary in the proper format. If there is an error when attempting to load the reservations, return an empty dictionary.





'''
Project 2 - Hotel Reservation System (Part 2) - Spring 2026  
Author: Sabina Borjes, sabinaborjes 

In this program, I have expanded the hotel reservation system to include many new features: offering multiple room types, viewing reservations, and saving/loading reservations from a file. 
The user can create a reservation by entering their name, room type, number of nights, and age; the program calculates the total cost of the stay, including any age-based discounts and tax. 
The user can also view all current reservations, save reservations to a file, and load reservations from a file. After completing an action, the menu is shown again so the user can make another selection or exit the program.

I have neither given or received unauthorized assistance on this assignment.
Signed:  Sabina Borjes
'''
# =============================================================================================================================================================================== #
# =============================================================================================================================================================================== #

def print_menu():

    ''' This function takes no parameters and does not return a value.
    This function prints a welcome message and the menu options for the user to chose from. 
    The user can either create a reservation by entering '1' or exit the program by entering 2. '''
    print('Select an option from the following menu:\n'
          '1. Create a reservation\n'
          '2. View reservations\n'
          '3. Edit Reservations\n'
          '4. Delete reservations\n'
          '5. Save reservations\n'
          '6. Load reservations\n'
          '7. Exit the program')
# =============================================================================================================================================================================== #
# =============================================================================================================================================================================== #

def calculate_discounted_rate(standard_rate, guest_age):
    ''' Accepts two integer parameters representing the standard nightly rate and the guest's age. 
     It returns the discounted nightly rate if appropriate, aor the standard rate if no discount is applied.  '''
    if guest_age < 22:
        discounted_rate = standard_rate * 0.90 #  10% discount
    elif guest_age > 64:
        discounted_rate = standard_rate * 0.85 # 15% discount
    else:
        discounted_rate = standard_rate # No discount applied, return the standard rate
    return discounted_rate

# =============================================================================================================================================================================== #
# =============================================================================================================================================================================== #

def determine_standard_rate(room_type):
    '''Returns the standard nightly rate based on room type.'''

    rates = { #Standard rates for each room type
        "single" : 100.00, # Single room standard rate is $100.00
        "double" : 125.00, # Double room standard rate is $125.00
        "king" : 150.00, # King room standard rate is $150.00
        "suite" : 200.00 # # Suite room standard rate is $200.00 

    }

    return rates[room_type]

# =============================================================================================================================================================================== #
# =============================================================================================================================================================================== #

def calculate_reservation_total(room_type, stay_length, guest_age):
    ''' Accepts three integer parameters representing the room_type, the number of nights, and the guest's age.
    The subtotal is computed by multiplying the number of nights by the nightly rate; the total cost is computed by adding a 6% tax to the subtotal;
    Lastly, the function returns the total cost of the reservation.  '''

    standard_rate = determine_standard_rate(room_type) # determine the standard rate for the room type with a call to determine_standard_rate function

    nightly_rate = calculate_discounted_rate(standard_rate, guest_age) # calculate the discounted nightly rate with a call to calculate_discounted_rate function
    
    subtotal = nightly_rate * stay_length # calculate the subtotal by multiplying the nightly rate by the number of nights
    total_cost = subtotal * 1.06  # Add 6% tax
    
    return total_cost # return the total cost of the reservation

# =============================================================================================================================================================================== #
# =============================================================================================================================================================================== #
def get_new_reservation_id(all_reservations):
    """
    Generates a new unique reservation ID based on the existing reservation dictionary.

    Parameters:
    all_reservations (dict): Dictionary containing all reservations where keys are reservation IDs.

    Returns:
    int: A new reservation ID
    """
    if not all_reservations:
        # If dictionary is empty, start reservation IDs from 1
        return 1
    
    # Extract the existing IDs and find the maximum
    existing_ids = list(all_reservations.keys())
    
    # If IDs are not integers, convert them safely
    try:
        max_id = max(int(rid) for rid in existing_ids)
    except ValueError:
        raise ValueError("All reservation IDs must be integers or string representations of integers.")
    
    # New ID is max existing ID + 1
    return max_id + 1

# =============================================================================================================================================================================== #
# =============================================================================================================================================================================== #

def create_reservation(all_reservations=None):
    '''Collect reservation information, add it to the dictionary, and return the dictionary.'''

    if all_reservations is None:
        all_reservations = {}

    available_room_types = ['single', 'double', 'king', 'suite'] # list of available room types to check user input against for validity

    print("Creating new reservation...") # print message to user that reservation is being created

    first_name = input("What is the guest's first name? ") # Asks the user for the guest's first name and store it in a variable called first_name
    last_name = input("What is the guest's last name? ") # Asks the user for the guest's last name and store it in a variable called last_name

    while True:
        room_type = input("What type of room (single, double, king, suite)? ").strip().lower() # strip and lower to try and prevent user error (increases acceptability to the program)
        if room_type in available_room_types:
            break
        print("Invalid room type. Please reenter: ") # if the user input is not valid, print error message and ask for input again until valid input is received

    try:
        stay_length = int(input("How many nights? ")) # Asks the user for the number of nights and store it in a variable called stay_length; convert the input to an integer
        guest_age = int(input("What is the age of the primary guest? ")) # Asks the user for the age of the primary guest and store it in a variable called guest_age; convert the input to an integer
    except ValueError:
        print("Invalid input. Please enter numeric values where required.")
        return all_reservations
        
    total_cost = calculate_reservation_total(room_type, stay_length, guest_age) # calculate the total cost of the reservation with a call to calculate_reservation_total function

    print(f"\nThank you {first_name} {last_name}.") # print a thank you message to the user that includes their first and last name
    print(f"Your {room_type} room for {stay_length} nights has been booked.") # print a message confirming the room type and number of nights booked
    print(f"The total cost of your reservation is: ${total_cost:.2f}\n") # print the total cost of the reservation in the monetary format shown in the examples, rounded to 2 decimal places

    reservation_id = get_new_reservation_id(all_reservations)
    reservation_data = [first_name, last_name, room_type, stay_length, guest_age]

    all_reservations[reservation_id] = reservation_data

    print(f"Total cost: ${total_cost:.2f} | Reservation ID: {reservation_id}")

    return all_reservations

# =============================================================================================================================================================================== #
# ====================================================================================================

def view_reservations(all_reservations):
    '''Print every reservation as a dictionary entry, including its reservation ID.'''

    print("Current reservations:\n")

    for reservation_id, reservation in all_reservations.items():
        first_name, last_name, room_type, stay_length, guest_age = reservation
        print(f"Reservation ID: {reservation_id}")
        print(f"Guest: {first_name} {last_name} (age {guest_age})")
        print(f"Room type: {room_type}")
        print(f"Number of nights: {stay_length}\n")

# =============================================================================================================================================================================== #
# =============================================================================================================================================================================== #

def edit_reservation(all_reservations):
    '''Prompt for a reservation ID and update only its room type and stay length.'''

    try:
        reservation_id = int(input("Enter the reservation ID to edit: ").strip())
    except ValueError:
        print("That reservation ID does not exist.")
        return all_reservations

    if reservation_id not in all_reservations:
        print("That reservation ID does not exist.")
        return all_reservations

    available_room_types = ['single', 'double', 'king', 'suite']
    while True:
        room_type = input("What is the new room type (single, double, king, suite)? ").strip().lower()
        if room_type in available_room_types:
            break
        print("Invalid room type. Please reenter: ")

    try:
        stay_length = int(input("How many nights? "))
    except ValueError:
        print("Invalid input. Please enter numeric values where required.")
        return all_reservations

    reservation = all_reservations[reservation_id]
    reservation[2] = room_type
    reservation[3] = stay_length

    total_cost = calculate_reservation_total(room_type, stay_length, reservation[4])
    print(f"The total cost of the reservation is: ${total_cost:.2f}")
    print("Reservation updated successfully.")
    return all_reservations

#=============================================================================================================================================================================
#=============================================================================================================================================================================

def delete_reservation(all_reservations):
    try:
        reservation_id = int(input("Enter the reservation ID to delete: ").strip())
    except ValueError:
        print("That reservation ID does not exist.")
        return all_reservations

    if reservation_id not in all_reservations:
        print("That reservation ID does not exist.")
        return all_reservations

    del all_reservations[reservation_id]
    print("That reservation has been deleted.")
    return all_reservations

#=============================================================================================================================================================================
#=============================================================================================================================================================================

def save_reservations(all_reservations):
    '''Save reservations as ID followed by the reservation fields.'''
    try:
        with open("reservations.txt", "w") as file:
            for reservation_id, reservation in all_reservations.items():
                first_name, last_name, room_type, stay_length, guest_age = reservation
                file.write(f"{reservation_id} {first_name} {last_name} {room_type} {stay_length} {guest_age}\n")
        print("Data saved successfully.")
    except Exception:
        print("There was an error saving the data.")

# =============================================================================================================================================================================
# ==============================================================================================================================================================================

def load_reservations():
    '''Load reservation IDs and data into a new dictionary.'''
    try:
        reservations = {}
        with open("reservations.txt", "r") as file:
            for line in file:
                reservation_id, first_name, last_name, room_type, stay_length, guest_age = line.strip().split()
                reservations[int(reservation_id)] = [
                    first_name,
                    last_name,
                    room_type,
                    int(stay_length),
                    int(guest_age)
                ]
        print("Data loaded successfully.")
        return reservations
    except Exception:
        print("There was an error loading the data.")
        return {}

# =============================================================================================================================================================================
# ===============================================================================================================

def main():
    ''' This function is the main entry point of the program. It initializes the master list of reservations and enters a loop to display the menu and handle user choices. '''
    
    all_reservations = {} # initialize an empty dictionary to store all reservations; this dictionary will be passed to the various functions that need access to the reservations data
    
    print("Welcome to the Python hotel reservation system!\n")
    
    choice = ''
    
    while True: # loop to continuously display the menu and handle user choices until the user chooses to exit the program
        print_menu() # call the print_menu function to display the menu options to the user
        choice = input("\nWhat is your selection? ") # prompt the user for their menu selection and store it in a variable called choice
        
        if choice == "1": # if the user chooses to create a reservation, call the create_reservation function and store the returned reservation in a variable; then append that reservation to the master list of reservations
            reservation = create_reservation()
            all_reservations.append(reservation)

        elif choice == "2": # if the user chooses to view reservations, call the view_reservations function and pass the master list of reservations as an argument to display the current reservations
            view_reservations(all_reservations)

        elif choice == "3":
            all_reservations = edit_reservation(all_reservations) # if the user chooses to edit a reservation, call the edit_reservation function and pass the master list of reservations as an argument to update the reservation; store the updated list back in the master list of reservations
        
        elif choice == "4":
            all_reservations = delete_reservation(all_reservations) # if the user chooses to delete a reservation, call the delete_reservation function and pass the master list of reservations as an argument to remove the reservation; store the updated list back in the master list of reservations     

        elif choice == "5": # if the user chooses to save reservations, call the save_reservations function and pass the master list of reservations as an argument to save the reservations to a file; print a message indicating that the reservations are being saved
            save_reservations(all_reservations)
        
        elif choice == "6": # if the user chooses to load reservations, call the load_reservations function and store the returned list of reservations in the master list of reservations; print a message indicating that the reservations are being loaded
            all_reservations = load_reservations()

        elif choice == "7":
            print("Now exiting program. Thanks for visiting!") # if the user chooses to exit the program, print a goodbye message and break out of the while loop to end the program
            break # exit the while loop

        else:
            print("Invalid choice. Please try again.") # if the user input does not match any of the valid options, print an error message and prompt for input again
# ============================================================================================================================================================================= #
# ============================================================================================================================================================================= #

if __name__ == "__main__":
    main()