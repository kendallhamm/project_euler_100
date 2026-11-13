# Hamm 12 NOV 26
# Fun to get back into it. Looked at Problem 28 thinking it would help but it didn't really help all that much. 

import time
from functions import is_prime

# Start the timer
start_time = time.perf_counter()

def rat(p,d): 
    # Check the ratio of diagonal primes (p) to all diagonals (d)
    ratio = p/d
    return ratio

def spiral():
    # Build out the spiral
    n = 1 # Starting value in center
    increm = 2 # To go from center to top r corner we increment by 2. 1 + 2 = 3
    allcornersL = [1] # Must cache 1 in this list because it will be in all diagonals later.
    primecornersL = [] # This will end up being just the diagonals (or corners, since they are corners as they're made/tested) that are prime.
    
    sidelength = 1 # for the inital 1x1 matrix that only value is 1.
    x = 1 # Placeholder/initiation
    y = 1 # Placeholder/initiation
    while rat(x,y) >= .1 : # once ratio < .10, exit loop.
        for c in range(n + increm,(n + 4*increm) + 1,increm): 
            # The range of this for loop was tricky.
            # start: at n + increm. first iteration: 1+ 2 = 3. 
            # stop: (n + 4 * increm) + 1. first iteration: 1 + (4 *2) + 1 = 10, because range is exclusive this means last value eval'd is 9.
            # increment by: increm. First iteration: 2
            if is_prime(c):
                primecornersL.append(c)
                allcornersL.append(c)
            else:
                allcornersL.append(c)
        n = c # reset n to be the bottom right corner of the current square. for first iteration, this is 9. 
        x = len(primecornersL) 
        y = len(allcornersL)
        increm += 2 # entire square now must grow by 2 (1 wider, 1 taller)
        sidelength += 2 # sidelength also grows by 2
    
    return sidelength
    # return sidelength,x,y, primecornersL, allcornersL 
        # Used this return to test sample values. By printing primecornersL and allcornersL you can see what it's counting and make sure it's working right. 

print(spiral())









end_time = time.perf_counter()
execution_time = end_time - start_time

print(f"Program took {execution_time:.6f} seconds to run.")
