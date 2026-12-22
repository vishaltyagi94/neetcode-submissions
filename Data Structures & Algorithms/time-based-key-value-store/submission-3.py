class TimeMap:

    def __init__(self):
        self.hashmap = {}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.hashmap:
            if timestamp in self.hashmap[key]:
                self.hashmap[key][timestamp].append(value)
            else:
                self.hashmap[key][timestamp] = [value]
        else:
            self.hashmap[key] = {}
            self.hashmap[key][timestamp] = [value]
        

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.hashmap:
            return ""
        hm = self.hashmap[key]
        if timestamp in hm:
            # print(hm[timestamp][0])
            return hm[timestamp][0]
        else:
            t = timestamp - 1
            while t not in hm and t >= 0:
                t -= 1
            return hm[t][0] if t >=0 else ""
        