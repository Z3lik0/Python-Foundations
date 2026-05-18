import os

# This signature is required for the automated grading to work.
# Do not rename the function or change its list of parameters!


# If the input file does not exist, the function should return False and not write any output file.
# If the input file does exist, but is empty, an empty output file should be written.
# An input file that only contains the header (Name) should result in a file that contains only the headers Firstname,Lastname.
# The last line of the output file should not contain the trailing newline character (\n).
# You can assume that the last line in the input file will never be an empty line.
def process_data(path_reading, path_writing):
    if not os.path.exists(path_reading):
        return False

    with open(path_reading, "r") as namefile:
        names_to_convert = namefile.readlines()

    if not names_to_convert:
        with open(path_writing, 'w') as f:
            f.close()
        return True

    with open(path_writing, 'w') as header:
            header.write("Firstname,Lastname")

    if len(names_to_convert) == 1:
            return True
        
    elif len(names_to_convert) > 1:        
        for name in names_to_convert[1:]:
            if ';' in name: #   lastname<SEMICOLON><SPACE>firstname
                name = name.strip()
                i = name.find(';')
                first = name[i+2:]
                last = name[:i]
                full = f'{first},{last}'
                with open(path_writing, 'a') as converted_names:
                    converted_names.write(f'\n{full}')
            else:           #   firstname<SPACE>lastname
                name = name.strip()
                i = name.find(' ')
                first = name[:i]
                last = name[i+1:]
                full = f'{first},{last}'
                with open(path_writing, 'a') as converted_names:
                    converted_names.write(f'\n{full}')
    return True
    

INPUT_PATH = "/Users/alina/Desktop/Inf1/Exercises/11/data-processing/task/my_data.txt"
OUTPUT_PATH = "/Users/alina/Desktop/Inf1/Exercises/11/data-processing/task/my_data_converted.txt"
process_data(INPUT_PATH, OUTPUT_PATH)
if os.path.exists(OUTPUT_PATH):
    with open(OUTPUT_PATH) as resultfile:
        print(resultfile.read())
else:
    print("No output file exists")
        








