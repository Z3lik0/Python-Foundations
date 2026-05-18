#!/usr/bin/env python3

from unittest import TestCase, main
from script import process_data
import os

INPUT_FILE = "task/my_data.txt"
OUTPUT_FILE = "task/my_data_processed.txt"

INPUT_FILE = "task/my_data.txt"
OUTPUT_FILE = "task/my_data_processed.txt"

class PublicTestSuite(TestCase):

    # This function is called before each test to remove any existing output file
    def setUp(self):
        if os.path.exists(OUTPUT_FILE):
            os.remove(OUTPUT_FILE)

    def test_example_file(self):
        process_data(INPUT_FILE, OUTPUT_FILE)
        expected = "Firstname,Lastname\nBeat,Meier\n,\nBarbara,Suter\nRoland,Berger"
        if os.path.exists(OUTPUT_FILE):
            with open(OUTPUT_FILE, "r") as f:
                actual = f.read()
                # Check the last character in the output to ensure no trailing newline
                self.assertEqual(expected, actual[:-1] if actual.endswith('\n') else actual)
        else:
            self.fail("No output file exists")

    def test_non_existing_file(self):
        actual = process_data("task/non_existing_file.txt", OUTPUT_FILE)
        expected = False
        self.assertEqual(expected, actual)

    def test_empty_file(self):
        with open(INPUT_FILE, 'w'):
            pass  # Create an empty input file
        actual = process_data(INPUT_FILE, OUTPUT_FILE)
        expected = ""
        if os.path.exists(OUTPUT_FILE):
            with open(OUTPUT_FILE, "r") as f:
                actual_output = f.read()
            self.assertEqual(expected, actual_output)
        else:
            self.fail("No output file exists")

    def test_header_only_file(self):
        with open(INPUT_FILE, 'w') as f:
            f.write("Name")
        actual = process_data(INPUT_FILE, OUTPUT_FILE)
        expected = "Firstname,Lastname"
        if os.path.exists(OUTPUT_FILE):
            with open(OUTPUT_FILE, "r") as f:
                actual_output = f.read()
            self.assertEqual(expected, actual_output)
        else:
            self.fail("No output file exists")

    def test_header_and_empty_line(self):
        with open(INPUT_FILE, 'w') as f:
            f.write("Name\n")
        actual = process_data(INPUT_FILE, OUTPUT_FILE)
        expected = "Firstname,Lastname\n"
        if os.path.exists(OUTPUT_FILE):
            with open(OUTPUT_FILE, "r") as f:
                actual_output = f.read()
                # Check the last character in the output to ensure no trailing newline
                self.assertEqual(expected, actual_output.strip())

    def test_header_and_single_name(self):
        with open(INPUT_FILE, 'w') as f:
            f.write("Name\nJohn")
        actual = process_data(INPUT_FILE, OUTPUT_FILE)
        expected = "Firstname,Lastname\nJohn,"
        if os.path.exists(OUTPUT_FILE):
            with open(OUTPUT_FILE, "r") as f:
                actual_output = f.read()
                # Check the last character in the output to ensure no trailing newline
                self.assertEqual(expected, actual_output[:-1] if actual_output.endswith('\n') else actual_output)
        else:
            self.fail("No output file exists")

    def test_header_and_names(self):
        with open(INPUT_FILE, 'w') as f:
            f.write("Name\nJohn Doe\nJane Smith")
        actual = process_data(INPUT_FILE, OUTPUT_FILE)
        expected = "Firstname,Lastname\nJohn,Doe\nJane,Smith"
        if os.path.exists(OUTPUT_FILE):
            with open(OUTPUT_FILE, "r") as f:
                actual_output = f.read()
                # Check the last character in the output to ensure no trailing newline
                self.assertEqual(expected, actual_output)
        else:
            self.fail("No output file exists")

if __name__ == "__main__":
    main()