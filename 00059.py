from functions import build_base_y
import time

# Start the timer
start_time = time.perf_counter()


# Start by testing out my old build_base_y function to refresh on the concepts.
# print(build_base_y(14,2)) # should equal 1110
# print(build_base_y(65,2)) # should equal 1000001

""" 
From claude:
XOR compares two numbers bit by bit in binary. The result bit is 1 if the two bits differ and 0 if they match:

65 XOR 42 = 107:

  65 = 1000001   (plain text, "A")
  42 = 0101010   (key)
 ---------------
 107 = 1101011   (cipher text)
 
 Another way to think about it- a 1 in the key flips the number above it, a 0 in the key leaves it alone. 

 In Python, XOR is ^ . ord("A") gives 65, and chr(65) gives "A".
 """ 

# print(chr(65)) --> this is a way to quickly build out all characters probably?
# print(ord("A")) 

# Bring in the values from other file.
with open('00059_cipher.txt', 'r') as file:
    ciphers = [int(x) for x in file.read().strip().split(',')]
    # Now i can call out any of these as a list.
    print(len(ciphers))

def xor_ops(start):
    # This function will test all possible keys to see what happens to the every third character, for the first 180 total characters (hence the 60 at the end).
    # The hope is that some of these keys will be tossed out because they will throw all kinds of gobbledygunk that is highly unlikely to appear in the message.
    for key in range(97,122+1): # keys must be a lower case letter according to the problem, range of lowercase letters is 97-122
        # https://www.sciencebuddies.org/science-fair-projects/references/ascii-table
        plainL = []
        for c in ciphers[start::3]: 
            # Every third value because there are 3 keys and will be used a,b,c over and over.
            # start allows us to easily start at the first value (0), then test the second (1), then test the third (2) to see how the potential keys could fit in.
            plain = c ^ key # ex: 107 ^ 42 = 65.
            # The above line applies the key to a cipher value and returns the decrypted value as plain.
            plainL.append(plain) #

        flag = True
        for i in plainL:
            if i in range(32,126+1): 
                # for the key to be a correct key we know all decrypted values will be in this range which is the range of lower,upper case letters and standard punctuation and a space in the english language. 
                # https://www.ascii-code.com/
                # if ALL the values are not, then that means the chosen key is incorrect, because when we did the xor_ops() function using the key to that ciphered value it returned some wild and non-english character. 
                continue
            else: 
                flag = False 
                break # can cease work on this key once one fails, because the entire list will be english lower/upper/punctuation.
        if flag == True:
            print(chr(key), ''.join(chr(i) for i in plainL[:60]))
            # If all of the plainL values are good print: key (as a letter, a, b,c etc) and a joined str of the first 60 plain characters it decrypted to.

# I wasn't sure what to do here. Claude coached me on running this xor_ops function and just eyeballing the values it returned for the first 60 iterations of each function. By doing this I was able to see only the values that passed the above test (all decrypted values in the given range) and then 'eyeball' which looked most likely to be part of a phrase/real words. It was actually quite easy. I am not sure of a way to do it that would screen it programmatically though. This technique required me to run xor_ops(0), 1, 2 as separate runs, one at a time to see what the most convincing keys were. 

# xor_ops(0) # ran this and got e as the only viable key  
# xor_ops(1) # ran this and got x as the only viable key
# xor_ops(2) # ran this and got p as the only viable key

# At this point I think the cipher keys are e, x, p from eyeballing the results of the above.

def decrypt(key1,key2,key3):
    plain_text = []
    ascii_text = []
    counter = 0
    keys = [key1, key2, key3]
    for v in ciphers: 
        if counter % 3 == 0: # these statements help assign which key for each letter since you use it for every third letter.
            which_key = 0
        elif counter % 3 == 1:
            which_key = 1
        elif counter % 3 == 2:
            which_key = 2
        counter += 1
        ascii_text.append(v ^ keys[which_key]) # for the answer to the problem
        plain_text.append(chr(v ^ keys[which_key])) # final decryption step, produces the message.
    print("".join(plain_text)) # takes plain_text out of a list and makes it a paragraph... about guess who!!
    print(sum(ascii_text))

decrypt(ord("e"), ord("x"), ord("p"))

# Fun problem, really neat to see how encryption actually works... had no idea!

end_time = time.perf_counter()
execution_time = end_time - start_time

print(f"Program took {execution_time:.6f} seconds to run.")