import re
import argparse
import os
import sys
from time import time


def adjust_results4_isadog(results_dic, dogfile):
    """
    Adjusts the results dictionary to determine if classifier correctly
    classified images as 'a dog' or 'not a dog'. Also determines if the
    pet image label is of-a-dog or not-a-dog.

    Parameters:
    ----------
    results_dic - Dictionary with 'key' as image filename and 'value' as a
                  List. The list contains:
                    index 0 = Pet Image Label (string)
                    index 1 = Classifier Label (string)
                    index 2 = 0/1 (1 = match, 0 = no match)
                  * index 3 = 0/1 (1 = Pet Image Label is a dog, 0 = not a dog)
                  * index 4 = 0/1 (1 = Classifier Label is a dog, 0 = not a dog)
                  * Indexes 3 & 4 are added by this function

    dogfile   - A text file that contains names of all dogs from the
                classifier, one dog name per line.

    Returns:
    -------
    None - modifies results_dic in-place.
    """
    # Build a set of normalized dog names
    dognames = set()
    try:
        with open(dogfile, "r", encoding="utf-8") as f:
            for line in f:
                name = line.strip().lower()
                if not name:
                    continue
                if name in dognames:
                    print(f"WARNING: Duplicate dog name found in {dogfile!r}: '{name}'")
                dognames.add(name)
    except FileNotFoundError:
        raise

    # For each result entry, determine whether pet label and classifier labels are dogs
    for key, value in results_dic.items():
        # Guard: ensure value has at least two elements
        if not isinstance(value, list) or len(value) < 2:
            raise ValueError(f"results_dic['{key}'] must be a list with at least two elements (pet_label, classifier_label)")

        pet_label = value[0].strip().lower()
        classifier_label = value[1].lower()

        pet_is_dog = 1 if pet_label in dognames else 0

        # Split classifier_label on common separators (comma, pipe) and strip each part
        classifier_is_dog = 0
        parts = [p.strip() for p in re.split(r',|\|', classifier_label) if p.strip()]
        for part in parts:
            if part in dognames:
                classifier_is_dog = 1
                break

        # Append results for indexes 3 and 4
        value.extend([pet_is_dog, classifier_is_dog])


def main():
    parser = argparse.ArgumentParser(description="Adjust results to indicate dog/non-dog labels and time the run")
    parser.add_argument('--dogfile', required=True, help='Path to text file containing dog names, one per line')
    args = parser.parse_args()

    # TODO: 1 - Start timer BEFORE main code
    start_time = time()

    # Validate dogfile exists
    if not os.path.isfile(args.dogfile):
        print(f"ERROR: dogfile not found: {args.dogfile}")
        sys.exit(1)

    # =============================================
    # ... (all your main logic goes here) ...
    # For now we demonstrate calling adjust_results4_isadog with an empty results dict.
    # Replace this with the real results_dic from your program.
    # =============================================

    results_dic = {}

    # TODO: 4 - Replace None with in_arg.dogfile
    adjust_results4_isadog(results_dic, args.dogfile)

    # TODO: 1 - Stop timer AFTER main logic
    end_time = time()

    # Compute overall runtime in seconds
    tot_time = end_time - start_time

    # Format: hh:mm:ss
    print("\n** Total Elapsed Runtime:",
          str(int((tot_time / 3600))) + ":" +
          str(int((tot_time % 3600) / 60)) + ":" +
          str(int((tot_time % 3600) % 60)))


if __name__ == '__main__':
    main()
