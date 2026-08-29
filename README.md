# AWS AI Programming with Python - Project 1: Image Classifier for a Dog Breed Identification App

This repository contains the completed Project 1 for the **Udacity AWS AI Programming with Python Nanodegree**.

## Project Overview
The objective of this project is to use a pretrained Deep Learning Convolutional Neural Network (CNN) image classifier to identify dog breeds from images. The application compares three different CNN architectures—**ResNet**, **AlexNet**, and **VGG**—to evaluate which model performs best in terms of classification accuracy and runtime efficiency.

### Key Tasks Accomplished
- **Timing Execution:** Measured total program runtime across various classification batches.
- **Command Line Interface:** Configured dynamic CLI arguments for image directories, CNN architectures, and reference dog name lists using `argparse`.
- **Label Parsing:** Extracted ground-truth labels directly from pet image filenames.
- **Classification Pipeline:** Integrated PyTorch pretrained models to predict image labels and formatted outputs for standardization.
- **Dog vs. Non-Dog Verification:** Evaluated whether predictions correctly distinguished dogs from other animals and inanimate objects.
- **Statistical Analysis & Reporting:** Computed match percentages, correct breed classification rates, and generated structured diagnostic reports for model comparison.

---

## File Structure

- `check_images.py` - Main orchestration script that runs the classification pipeline.
- `get_input_args.py` - Parses command-line arguments (`--dir`, `--arch`, `--dogfile`).
- `get_pet_labels.py` - Formats ground-truth pet labels from filenames.
- `classify_images.py` - Runs the classifier on images and stores predicted labels.
- `adjust_results4_isadog.py` - Flags whether classified labels correspond to dogs.
- `calculates_results_stats.py` - Computes performance metrics and percentages.
- `print_results.py` - Formats and outputs the summary statistics and misclassifications.
- `run_models_batch.sh` - Shell script to execute batch runs across all 3 CNN architectures on the test dataset.
- `run_models_batch_uploaded.sh` - Shell script to classify custom uploaded test images.
- `check_images.txt` - Written analysis and answers evaluating model performance.

---

## Resources & Acknowledgements

The following resources, references, and documentation were utilized during the implementation of this project:

- **Course Material:** Udacity AWS AI Programming with Python Nanodegree curriculum and project guidelines.
- **Pretrained Models:** PyTorch `torchvision.models` documentation for ResNet, AlexNet, and VGG architectures.
- **Python Documentation:** Official Python 3 `argparse`, `time`, and `os` library references.
- **ImageNet Class Index:** Human-readable class ID mappings from ImageNet dataset references.
- **Peer & AI Collaborative Review:** AI guidance (Gemini) for code debugging, indentation fixes, and repository verification.
