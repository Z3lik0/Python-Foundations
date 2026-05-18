#!/usr/bin/env python3
import unittest
from unittest import TestCase
from clean_vd_game import move
import re


# You are supposed to develop the functionality in a test-driven way.
# Think about relevant test cases and extend the following test suite
# until all requirements of the description are covered. The test suite
# will be run against various correct and incorrect implementations, so
# make sure that you only test the `move` function and stick strictly
# to its defined signature.
#
# Make sure that you define test methods and that each method
# _directly_ includes an assertion in the body, or -otherwise- the
# grading will mark the test suite as invalid.
class MoveTestSuite(TestCase):

    def test_move_right(self):
        state = (
            "#####   ",
            "###    #",
            "#   o ##",
            "   #####"
        )
        actual = move(state, "right")
        expected = (
            (
                "#####   ",
                "###    #",
                "#    o##",
                "   #####"
            ),
            ("left", "up")
        )
        # uncomment the following line once you've implemented move
        self.assertEqual(expected, actual)

    def test_move_up(self):
        #NOTE: this test case is buggy and needs fixing!
        state = (
            "#####   ",
            "###    #",
            "#   o ##",
            "   #####"
        )
        actual = move(state, "up")
        expected = (
            (
                '#####   ',
                '### o  #',
                '#     ##',
                '   #####'
            ),
            ('down', 'left', 'right')
        )
        # uncomment the following line once you've implemented move
        self.assertEqual(expected, actual)

    def test_invalid_move(self):
        state = (
            "#####   ",
            "### o  #",
            "#   o ##",
            "   #####"
        )
        with self.assertRaises(Warning):
            move(state, "invalid_direction")

# qualification checks
    def test_dimensions(self):
        wrong_dimensions = tuple()
        with self.assertRaises(Warning):
            move(wrong_dimensions,'up')

    def test_empty_dimensions(self):
            empty_dimensions = (
            "",
            "",
            "",
            ""
        )
            with self.assertRaises(Warning):
                move(empty_dimensions,'up')

    def test_invalid_diff_length(self):
        state = (
            "#####  ",
            "###    #",
            "#   o ##",
            "    ######",  # Different length line
        )
        with self.assertRaises(Warning):
            move(state, "up")

    def test_no_player(self):
        state = ( # No player 'o'
            "#####   ",
            "###    #",
            "#       ",  
            "   #####"
        )
        with self.assertRaises(Warning):
            move(state, "up")

    def test_multiple_players(self):
        state = (
            "#####   ",
            "### o  #",
            "#   o ##",  # Two players
            "   #####"
        )
        with self.assertRaises(Warning):
            move(state, "up")
            
        self.fail("Code should not reach this point if a warning is raised")

    def test_invalid_characters_detection(self):
        valid_state = (
        "#####   ",
        "###    #",
        "#   o ##",
        "   #####"
        )

        for i in range(len(valid_state)):
            for j in range(len(valid_state[i])):
                with self.subTest(i=i, j=j, invalid_char='A'):
                    # Create a new game state with an invalid character at position (i, j)
                    invalid_state = list(valid_state)  # Create a copy of the list
                    invalid_state[i] = invalid_state[i][:j] + 'A' + invalid_state[i][j + 1:]

                    with self.assertRaises(Warning):

                        move(invalid_state, "up")

        with self.subTest("valid_state"):
            try:
                move(valid_state, "up")
            except Warning:
                self.fail()


if __name__ == '__main__':
    unittest.main()