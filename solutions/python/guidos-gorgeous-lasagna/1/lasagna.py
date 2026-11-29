"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""



EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 2

print(EXPECTED_BAKE_TIME);
print(PREPARATION_TIME);



def bake_time_remaining(elapsed_bake_time):
    """Calculate the bake time remaining.

    Parameters:
        elapsed_bake_time (int): The baking time already elapsed.

    Returns:
        int: The remaining bake time (in minutes) derived from 'EXPECTED_BAKE_TIME'.

    Function that takes the actual minutes the lasagna has been in the oven as
    an argument and returns how many minutes the lasagna still needs to bake
    based on the `EXPECTED_BAKE_TIME`.
    """
    return EXPECTED_BAKE_TIME - elapsed_bake_time

bake_time_remaining(30)



def preparation_time_in_minutes(number_of_layers):
    """Calculate the preparation time in minutes.

    Parameters:
        number_of_layers (int): The number of layers added in lasanga.

    Returns:
        int: The minimum preparation time (in minutes) derived from 'number_of_layers'.

    Function that takes the number of layers for preparation of lasagna  as
    an argument and returns how many minutes the lasagna needs for preparation
    based on the `number_of_layers`.
    """
    
    return PREPARATION_TIME * number_of_layers

preparation_time_in_minutes(2);




def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate the total elapsed time (prepping + baking) in minutes.

    Parameters:
        number_of_layers (int): The number of layers added in lasanga.
        elapsed_bake_time (int): The baking time already elapsed. 

    Returns:
        int: The total elapsed time (in minutes) derived from 'number_of_layers' and 'elapsed_bake_time'.

    Function that takes the number of layers for preparation of lasagna  as
    1st argument, elapsed baking time as 2nd argument and returns how many total minutes that the lasagna needs to be ready.
    """
    preparation_time_in_minutes = PREPARATION_TIME * number_of_layers
    
    return preparation_time_in_minutes + elapsed_bake_time

elapsed_time_in_minutes(3, 20);


