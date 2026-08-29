#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/adjust_results4_isadog.py
#
# PROGRAMMER: Hawatif Abdisalam
# DATE CREATED: 29/08/2026
# REVISED DATE:
# PURPOSE: Create a function adjust_results4_isadog that adjusts the results
#          dictionary to indicate whether or not the pet image label is of-a-dog,
#          and whether or not the classifier image label is of-a-dog.

def adjust_results4_isadog(results_dic, dogfile):
    """
    Adjusts the results dictionary to determine if the pet image label and
    classifier label are dogs or not dogs.

    Parameters:
      results_dic - Dictionary containing pet image and classifier labels.
      dogfile - Text file containing all dog breed names.

    Returns:
      None - results_dic is mutable, so no return is needed.
    """

    # Create dictionary to store dog names
    dognames_dic = dict()

    # Read dog names from the dog names file
    with open(dogfile, "r") as infile:
        for line in infile:
            dog_name = line.rstrip()

            if dog_name not in dognames_dic:
                dognames_dic[dog_name] = 1
            else:
                print("** Warning: Duplicate dog name found:", dog_name)

    # Go through each image in the results dictionary
    for key in results_dic:

        # Check if the pet image label is a dog
        if results_dic[key][0] in dognames_dic:
            pet_image_is_dog = 1
        else:
            pet_image_is_dog = 0

        # Check if the classifier label is a dog
        if results_dic[key][1] in dognames_dic:
            classifier_is_dog = 1
        else:
            classifier_is_dog = 0

        # Add both values to the results dictionary
        results_dic[key].extend([pet_image_is_dog, classifier_is_dog])