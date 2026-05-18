#!/usr/bin/env python3
from unittest import TestCase

import hamming_distance
from hamming_distance import spot_differences, hamming_dist 

# This test suite only tests whether the value returned by
# the solution function has the correct type. If this test
# passes, that does not mean that you will get any points.
# The grading system uses different, more exhaustive tests.

signal_sensor_1 = {"times": [0, 1, 2, 3, 4, 5],
                   "data": ["00101110", "11001011", "11110000", "01000011", "11001101", "00011011"]}
signal_sensor_2 = ("00101110", "11001001", "11110011", "01111011", "11001101", "00011011")

class PublicTestSuite(TestCase):
    def test_return_type(self):
        self.assertIn(type(hamming_dist(signal_sensor_1, signal_sensor_2)), [str, list])
