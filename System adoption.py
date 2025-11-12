try:
    dogs = ["Spots", "Coco", "Max"]
    # docstring
    def show_menu():
        """
            Displays a menu with the available options to manage the list of dogs.

            Args:
                None

            Returns:
                int: Number corresponding to the option selected by the user.
            """
        print("""Select the option you want to consult:
            1.- View dogs.
            2.- Add a dog.
            3.- Change a dog's name.
            4.- Give a dog up for adoption.
            5.- Exit the system
            """)
        return int(input())

    while True:
        option = show_menu()
        if option == 1:
            print("View dogs")
            print(dogs)
            # implement here the action to consult dogs
        elif option == 2:
            print("Add a dog")
            dog_name = input()
            dogs.append(dog_name)
        elif option == 3:
            print("Change a dog's name.")
            print("Enter the name you want to replace")
            old_name = input()
            if old_name in dogs:
                print("Enter the new name")
                new_name = input()
                index = dogs.index(old_name)
                dogs[index] = new_name
                print(f"The name '{old_name}' was changed to '{new_name}'.")
            else:
                print("That dog is not on the list.")
        elif option == 4:
            print("Give a dog up for adoption.")
            print("Enter the name of the dog you want to adopt")
            adoption_dog = input()
            if adoption_dog in dogs:
                dogs.remove(adoption_dog)
                print(f"You adopted {adoption_dog} \n Take good care of it :))")
        else:
            break
except ValueError:
    print("Please enter a valid dog name available in the system")