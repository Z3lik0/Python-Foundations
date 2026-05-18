#!/usr/bin/env python3
# This signature is required for the automated grading to work.
# Do not rename the function or change its list of parameters!
import os

def process_data(path_reading, path_writing):
    if not os.path.exists(path_reading):
        # If the input file does not exist, return False and do not write any output file.
        return False

    with open(path_reading, 'r') as infile, open(path_writing, 'w') as outfile:
        # Read the header
        header = infile.readline().strip()

        # Write the header to the output file
        outfile.write("Firstname,Lastname\n")

        # Process each line in the input file
        for line in infile:
            line = line.strip()
            
            # Check if the line is empty
            if not line:
                outfile.write(",\n")
                continue

            # Split the line based on the presence of ';' or ' '
            if ';' in line:
                lastname, firstname = line.split(';')
            else:
                firstname, lastname = line.split(' ')

            # Write the processed data to the output file
            outfile.write(f"{firstname},{lastname}\n")

    return True

# The following line calls your solution function with the provided input file
# and then attempts to read and print the contents of the resulting output file.
# You do not need to modify these lines.
INPUT_PATH = "/Users/alina/Desktop/Inf1/Exercises/11/data-processing/task/my_data.txt"
OUTPUT_PATH = "/Users/alina/Desktop/Inf1/Exercises/11/data-processing/task/my_data_processed.txt"
process_data(INPUT_PATH, OUTPUT_PATH)
if os.path.exists(OUTPUT_PATH):
    with open(OUTPUT_PATH) as resultfile:
        print(resultfile.read())
else:
    print("No output file exists")

