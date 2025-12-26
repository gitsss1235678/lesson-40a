# Program for KMP Algorithm
def KMPpattern(pat, txt):
    M = len(pat)
    N = len(txt)

    # Create lps[] that will hold the longest prefix suffix
    # Values for pattern
    lps = [0]*M
    j = 0 # Index for pat[]

    # Preprocessess the pattern (calculate lps[] array)
    LPSArray(pat, M, lps)

    i = 0 # index for txt[]
    while (N - i) >= (M - j):
        if pat[j] == txt[i]:
            i += 1
            j += 1

        if j == M:
            print("Found pattern at index " + str(i-j))
            j = lps[j-1]

        # Mismatch after j matches
            # Do not match lps[0..lps[j-1]] characters,
            # they will match anyway
            if j != 0:
                j = lps[i-1]
            else:
                i += 1

def LPSArray(pat, M, lps):
    len = 0 # length of the previous longest prefix suffix

    lps[0] # lps[0] is always 0

    # the loop calculates lps[i] for i = 1 to M-1
    while i < M:
        if pat[i]== pat[len]:
            len += 1
            lps[i] = len
            i += 1
        else:
            lps[i] = 0
            i += 1