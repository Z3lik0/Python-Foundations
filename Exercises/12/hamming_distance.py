#!/usr/bin/env python3


# Complete the following to implement the described hamming distance function.
# This signature is required for the automated grading to work.
# Do not rename the function or change its list of parameters!

def hamming_dist(signal_1, signal_2):
    output = []

    #check for empty data sets
    l1, l2 = len(signal_1["data"]), len(signal_2)

    if l1 == 0 or l2 == 0:
        return "Empty signal on at least one of the sensors"
    #check for different dataset size
    elif l1 != l2:
        return "Sensor defect detected"
    
    else:
        #iterate through individual signals
        for i, signal_2_i in enumerate(signal_2):
            signal_1_i = signal_1["data"][i]

            #check for different length in signal
            if len(signal_1_i) != len(signal_2_i):
                return "Sensor defect detected"
                    
            else: 
                if signal_1["data"][i] != signal_2[i]:
                    #append tuples to output list
                    output.append(spot_differences(signal_1_i, signal_2_i)) #check for differences in signals
                
             
    return output


#check for differences in signals
def spot_differences(sig1, sig2):
    #counter:
    ham_d = 0
    #iterate through each symbol
    for i in range(len(sig1)):
            if sig1[i] != sig2[i]:
                ham_d += 1
            else: 
                continue
    return (sig1, sig2, ham_d)


# The following lines print your function's output for an exemplary input to the console.
# Note that this does not include any of the mentioned edge cases for defective sensors or signals of different lenghts.
# Try to write your own tests for this.

signal_sensor_1 = {"times": [0, 1, 2, 3, 4, 5],
                   "data": ["00101110", "11001011", "11110000", "01000011", "11001101", "00011011"]}
signal_sensor_2 = ("00101110", "11001001", "11110011", "01111011", "11001101", "00011011")
print(hamming_dist(signal_sensor_1, signal_sensor_2))
