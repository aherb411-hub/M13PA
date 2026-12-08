
#penguin_stats.py
#Alexandria Herbert
#11-23-26
#Functions for calculating and classifying penguin statistics

#calculate species percentage
def calculate_percentage(count, total):
    percentage = count / total * 100
    return percentage

    #classify species based on percentage
def classify_species(percent):
    if percent < 25:
        return "small"
    elif (percent >= 25) and (percent < 40):
        return "medium"
    else:
        return "large"

        #species relative position
def get_position_description(selected_species, largest_species, smallest_species):
    if selected_species == largest_species:
        return "largest"
    elif selected_species == smallest_species:
        return "smallest"
    else:
        return "middle-sized"
