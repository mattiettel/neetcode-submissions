class TimeMap:

    def __init__(self):
        self.value_dict = dict()

    def set(self, key: str, value: str, timestamp: int) -> None:
        # Create list if key does not exist yet
        if not key in self.value_dict:
            self.value_dict[key] = []
        
        self.value_dict[key].append([timestamp, value])

    def get(self, key: str, timestamp: int) -> str:
        # Default return value "" if no timestamp
        value = ""
        # Default empty list [] if no key
        ts_val = self.value_dict.get(key, [])

        l, r = 0, len(ts_val) - 1
        while l <= r:
            m = l + (r-l) // 2
            if ts_val[m][0] <= timestamp:
                # Update value to smallest avialable
                value = ts_val[m][1]
                l = m + 1
            else:
                r = m - 1

        return value