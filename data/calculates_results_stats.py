#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/calculates_results_stats.py

# PROGRAMMER: Hawatif Abdisalam
# DATE CREATED: 29/08/2026
# REVISED DATE:
# PURPOSE: Create a function calculates_results_stats that calculates the
#          statistics of the results of the program run using the classifier's
#          model architecture to classify the images.

def calculates_results_stats(results_dic):
    """
    Calculates statistics of the results of the program run using the
    classifier's model architecture to classify pet images.

    Parameters:
      results_dic - Dictionary with key as image filename and value as a List:
                    index 0 = pet image label
                    index 1 = classifier label
                    index 2 = 1/0 where 1 = labels match
                    index 3 = 1/0 where 1 = pet image is a dog
                    index 4 = 1/0 where 1 = classifier says image is a dog

    Returns:
      results_stats_dic - Dictionary containing counts and percentages.
    """

    # Create the results statistics dictionary
    results_stats_dic = dict()

    # Initialize counters
    n_images = len(results_dic)
    n_dogs_img = 0
    n_notdogs_img = 0
    n_match = 0
    n_correct_dogs = 0
    n_correct_notdogs = 0
    n_correct_breed = 0

    # Iterate through every image in the results dictionary
    for key in results_dic:

        # Count label matches
        if results_dic[key][2] == 1:
            n_match += 1

        # Check if the actual pet image is a dog
        if results_dic[key][3] == 1:

            # Count dog images
            n_dogs_img += 1

            # Check if classifier correctly identified it as a dog
            if results_dic[key][4] == 1:
                n_correct_dogs += 1

            # Check if classifier correctly identified the breed
            if results_dic[key][2] == 1:
                n_correct_breed += 1

        else:

            # Count non-dog images
            n_notdogs_img += 1

            # Check if classifier correctly identified it as NOT a dog
            if results_dic[key][4] == 0:
                n_correct_notdogs += 1

    # Store counts in results statistics dictionary
    results_stats_dic['n_images'] = n_images
    results_stats_dic['n_dogs_img'] = n_dogs_img
    results_stats_dic['n_notdogs_img'] = n_notdogs_img
    results_stats_dic['n_match'] = n_match
    results_stats_dic['n_correct_dogs'] = n_correct_dogs
    results_stats_dic['n_correct_notdogs'] = n_correct_notdogs
    results_stats_dic['n_correct_breed'] = n_correct_breed

    # Calculate percentage of correctly matched labels
    if n_images > 0:
        results_stats_dic['pct_match'] = (n_match / n_images) * 100
    else:
        results_stats_dic['pct_match'] = 0.0

    # Calculate percentage of correctly classified dogs
    if n_dogs_img > 0:
        results_stats_dic['pct_correct_dogs'] = (
            n_correct_dogs / n_dogs_img
        ) * 100

        # Calculate percentage of correctly classified dog breeds
        results_stats_dic['pct_correct_breed'] = (
            n_correct_breed / n_dogs_img
        ) * 100
    else:
        results_stats_dic['pct_correct_dogs'] = 0.0
        results_stats_dic['pct_correct_breed'] = 0.0

    # Calculate percentage of correctly classified non-dogs
    if n_notdogs_img > 0:
        results_stats_dic['pct_correct_notdogs'] = (
            n_correct_notdogs / n_notdogs_img
        ) * 100
    else:
        results_stats_dic['pct_correct_notdogs'] = 0.0

    # Return the completed statistics dictionary
    return results_stats_dic