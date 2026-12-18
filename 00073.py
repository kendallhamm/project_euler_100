# 17 DEC 26
import time

# Start the timer
start_time = time.perf_counter()


""" For each fraction I need to find a way to know that it is reduced. If it is reduced, the highest common factor (HCF) for n and d is 1.
"""

def GCD(top: int,bottom: int):
    import math
    return math.gcd(top,bottom)

def HCF(top: int,bottom: int):
    # This function will find the highest common factor of both numbers.
    top_factors = []
    bottom_factors = []

    for i in range(top,0,-1):
        if top % i == 0:
            top_factors.append(i)
    for j in range(bottom, 0, -1):
        if bottom % j == 0:
            bottom_factors.append(j)
    high_common = max(set(top_factors) & set(bottom_factors))

    return high_common
    # Mathematically this is a correct way to get a highest common factor (same as greatest common denom)
    # However, it is incredibly inefficient. 
    # After some research I realized that the math library has a GCD function that worked very quickly to get the answer. 

def main():
    ceiling = 12000
    count = 0
    # make a function that scrolls through possible n and d's
    RPFs = {}
    for d in range(ceiling + 1):
        RPFs[d] = []
        for n in range((d // 3) + 1, (d + 1) // 2, 1): # n < d, check every n from 1 to .5d
            # Start: integer division of d by 3, then add 1 to ensure you are LARGER than 1/3.
                # Example: d = 14, the inner loop starts at 14//3 = 4, +1 = 5 so 5/14 (.35)
            # Stop: add 1 to d then integer div by 2 to make sure you are SMALLER than 1/2.
                # Example: d = 14, 14+1 // 2 = 7. Range is exclusive so this would actually stop at 7-1=6. 6/14=.43
            if GCD(n,d) == 1:
                # Only need to report (and store) the n/d that are in this range.
                # Pivoted away from using my own HCF function for efficiency.
                RPFs[d].append(n)
        count += len(RPFs[d])
    print(count)
main()

# General plan.
    # maka a function that checks if a specific n and d make a reduced proper fraction: if they have a HCF of 1. 
    # in my HCF function if the returned value is not 1, you can skip to the next n for that d. 
    # only store fractions that are actual HCF = 1
    # how to store them? perhaps as a dict where the key is the d and the value is a list of the acceptable n's.
        # This dict storage technique worked well!

# End the timer
end_time = time.perf_counter()
execution_time = end_time - start_time

print(f"Program took {execution_time:.6f} seconds to run.")
