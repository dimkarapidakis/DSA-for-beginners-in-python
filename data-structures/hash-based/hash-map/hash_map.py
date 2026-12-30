# Hash Map with chaining


class HashMap:
    def __init__(self, size=5):
        self.size = size
        self.buckets = []
        for i in range(size):
            self.buckets.append([])

    # turns a text key into a bucket number
    def hash(self, key):
        total = 0
        for i in key:
            total += ord(i)
        return total % self.size

    def put(self, key, value):
        bucket = self.buckets[self.hash(key)]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])

    def get(self, key):
        bucket = self.buckets[self.hash(key)]
        for pair in bucket:
            if pair[0] == key:
                return pair[1]
        return None

    def remove(self, key):
        bucket = self.buckets[self.hash(key)]
        for i in range(len(bucket)):
            if bucket[i][0] == key:
                bucket.pop(i)
                return


# ---- example ----

if __name__ == "__main__":
    ages = HashMap()
    ages.put("ab", 1)
    ages.put("ba", 2)
    ages.put("c", 3)

    for i in range(ages.size):
        print("bucket", i, ages.buckets[i])

    print("get ba:", ages.get("ba"))

    ages.put("ba", 50)
    print("get ba after update:", ages.get("ba"))

    ages.remove("ab")
    print("get ab after remove:", ages.get("ab"))
