class TimeMap:

    #always have to refer to myself as self. 

    def __init__(self):
        #this is the constructor? i guess it is the fields?
        self.db = {}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.db:
            self.db[key] = []
        self.db[key].append((timestamp, value))


        

    def get(self, key: str, timestamp: int) -> str:
        #return the value associated with the largest timestamp_prev
        if key not in self.db:
            return ""
        values = self.db[key]
        left = 0
        right = len(values) - 1

        if values[0][0] > timestamp:
            return ""

        while left <= right:
            middle = (right - left) // 2 + left
            if timestamp == values[middle][0]:
                return values[middle][1]
            elif timestamp < values[middle][0]:
                right = middle - 1
            else:
                left = middle + 1
                
        
        return values[left-1][1]


        
