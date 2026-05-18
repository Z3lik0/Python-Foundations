#!/usr/bin/env python3

from unittest import TestCase
from Exercises.profanity_filter.tasks.ProfanityFilter import ProfanityFilter

class PublicTestSuite(TestCase):

    def test_example(self):
        f = ProfanityFilter(["duck", "shot", "batch", "mastard"], "?#$")
        msg = "abc defghi mastard jklmno"
        actual = f.filter(msg)
        expected = "abc defghi ?#$?#$? jklmno"
        self.assertEqual(expected, actual)

    def test_case_insensititvity(self):
        f = ProfanityFilter(["duck", "shot", "batch", "mastard"], "?#$")
        msg = "AbC deFHLhI masTard jkLSdfmno"
        expected = "AbC deFHLhI ?#$?#$? jkLSdfmno"
        actual = f.filter(msg)
        self.assertEqual(expected,actual)

    def test_case_within_word(self):
        f = ProfanityFilter(["duck", "shot", "batch", "mastard"], "?#$")
        msg = "abc defghimastardjklmno"
        expected = "abc defghi?#$?#$?jklmno"
        actual = f.filter(msg)
        self.assertEqual(expected,actual)
    
    def test_case_multiple(self):
        f = ProfanityFilter(["duck", "shot", "batch", "mastard"], "?#$")
        msg =  "abc defghimastardjklmnoshot"
        expected =  "abc defghi?#$?#$?jklmno?#$?"
        
    def test_case_different_order(self):
        f = ProfanityFilter(["apple, banana, watermelon, plum, peach"], "?<3!")
        msg =  "Man i just adore fruits, like applse, peaches, watermelons.. plums!"
        expected =  "abc defghi?#$?#$?jklmno?#$?"

    # This current test suite only contains one very basic test case. By now,
    # you have some experience in writing test cases. We strongly ecncourage
    # you to implement further test cases. The additional tests can be run via
    # 'Test&Run' in ACCESS. These tests won't affect the grading of your solution
    # directly, but they can help you with identifying relevant corner cases
    # that you have to consider in your implementation.
