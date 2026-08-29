
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/classify_images.py
#
# PROGRAMMER: Hawatif Abdisalam
# DATE CREATED: 29/08/2026
# REVISED DATE:
# PURPOSE: Create a function classify_images that uses the classifier function
#          to create the classifier labels and then compares the classifier
#          labels to the pet image labels.
#
##
# Imports classifier function for using CNN to classify images
from classifier import classifier


# TODO 3: Define classify_images function
def classify_images(images_dir, results_dic, model):
    """
    Creates classifier labels with classifier function, compares pet labels to
    the classifier labels, and adds the classifier label and the comparison of
    the labels to the results dictionary using the extend function.
    """

    # Iterates through each filename in the results dictionary
    for key in results_dic:

        # Creates the full path to the image
        image_path = images_dir + "/" + key

        # Classifies the image using the selected CNN model
        classifier_label = classifier(image_path, model)

        # Formats the classifier label
        classifier_label = classifier_label.lower().strip()

        # Adds the classifier label to the results dictionary
        results_dic[key].append(classifier_label)

        # Checks if the pet image label is contained in the classifier label
        if results_dic[key][0] in classifier_label:
            # Labels match
            results_dic[key].append(1)
        else:
            # Labels do not match
            results_dic[key].append(0)

