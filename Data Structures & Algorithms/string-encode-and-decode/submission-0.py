class Solution:

    def encode(self, strs: List[str]) -> str:
        """Encodes List[str]->str via pattern `#x#`, where x is the word length."""
        s = []
        # Each #x# inserts the number of letters in x before the word
        for w in strs:
            s.append("#")
            s.append(str(len(w)))
            s.append("#")
            s.append(w)
        return "".join(s)

    def decode(self, s: str) -> List[str]:
        """Decodes str->List[str] by identifying pattern `#x#` where x is the word length."""
        # --- 1. Initialization ---
        strs = []
        i, j = 0, 0
        word_len = 0

        # --- 2. Main Loop: Go over s once (O(N)) ---
        while i < len(s):
            # A. Start recording at `#` until we find the next `#`. This is the word length.
            # Expected to start at i==0
            if s[i] == "#":
                # B. Save word length on temp_len (for multiple digits)
                temp_len = ""
                # C. Skip one because at s[i] == "#"
                j = i+1
                # D. Go until we hit the next `#`
                while s[j] != "#" and j < len(s):
                    temp_len += s[j]
                    j+=1
                # E. Save the number of letters into word_len
                word_len = int("".join(temp_len))
                # Word starts after the final `#`
                word_start = j + 1
                # Add 1 because slicing is exclusive
                word_end = j + word_len+1
                # F. Add word to strs
                strs.append(s[word_start:(word_end)])
                # G. Go to the end of the word, reset word_len
                i = word_end
                word_len = 0
            # Fallback in case the condition breaks
            else:
                i+=1

        return strs
