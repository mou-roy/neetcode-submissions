class Solution:

    def encode(self, strs):
        """
        Encodes a list of strings into a single string.
        """
        res = ""

        for s in strs:
            res += str(len(s)) + "#" + s

        return res


    def decode(self, s):
        """
        Decodes a single string into a list of strings.
        """
        res = []
        i = 0

        while i < len(s):
            j = i

            # Find the '#' separator
            while s[j] != "#":
                j += 1

            # Characters before '#' give the length of the string
            length = int(s[i:j])

            # Extract the actual string
            res.append(s[j + 1 : j + 1 + length])

            # Move i to the beginning of the next encoded string
            i = j + 1 + length

        return res