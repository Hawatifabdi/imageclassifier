#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/print_results.py
# PROGRAMMER: Hawatif Abdisalam
# DATE CREATED: 29/08/2026
# REVISED DATE:
# PURPOSE: Create a function print_results that prints the results statistics
#          from the results statistics dictionary and optionally prints
#          incorrectly classified dogs and dog breeds.


def print_results(
    results_dic,
    results_stats_dic,
    model,
    print_incorrect_dogs=False,
    print_incorrect_breed=False,
):
    """Prints summary results on the classification and optionally prints

    incorrectly classified dogs and incorrectly classified dog breeds.

    Parameters:
      results_dic - Dictionary containing image classification results.
      results_stats_dic - Dictionary containing calculated statistics.
      model - CNN model architecture used for classification.
      print_incorrect_dogs - True to print incorrectly classified dogs.
      print_incorrect_breed - True to print incorrectly classified breeds.

    Returns:
      None
    """
    print("\n\n*** Results Summary for CNN Model Architecture", model.upper(), "***")
    print(f"{'N Images':20}: {results_stats_dic['n_images']:3d}")
    print(f"{'N Dog Images':20}: {results_stats_dic['n_dogs_img']:3d}")
    print(f"{'N Not-Dog Images':20}: {results_stats_dic['n_notdogs_img']:3d}")

    print("\nResults Statistics:")
    for key, val in results_stats_dic.items():
        if key.startswith("pct"):
            print(f"{key:25}: {val:5.1f}%")

    # If print_incorrect_dogs == True AND there were misclassified dogs/not-dogs
    if print_incorrect_dogs and (
        (results_stats_dic["n_correct_dogs"] + results_stats_dic["n_correct_notdogs"])
        != results_stats_dic["n_images"]
    ):
        print("\n*** Misclassified Dogs and Non-Dogs ***")
        for key in results_dic:
            # sum(is_dog, is_classified_dog) == 1 means one thinks it's a dog, the other doesn't
            if sum(results_dic[key][3:5]) == 1:
                print(
                    f"Real: {results_dic[key][0]:>26}   Classifier: {results_dic[key][1]:>30}"
                )

    # If print_incorrect_breed == True AND there were misclassified dog breeds
    if print_incorrect_breed and (
        results_stats_dic["n_correct_dogs"] != results_stats_dic["n_correct_breed"]
    ):
        print("\n*** Misclassified Dog Breeds ***")
        for key in results_dic:
            # Both agree it is a dog (sum == 2), but classifier label does not match ground truth (index 2 == 0)
            if sum(results_dic[key][3:5]) == 2 and results_dic[key][2] == 0:
                print(
                    f"Real: {results_dic[key][0]:>26}   Classifier: {results_dic[key][1]:>30}"
                )