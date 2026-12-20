from time import perf_counter


def has_duplicates_slow(data):
    for i in range(len(data)):
        for j in range(i + 1, len(data)):
            if data[i] == data[j]:
                return True
    return False


def has_duplicates_fast(data):
    seen = set()
    for value in data:
        if value in seen:
            return True
        seen.add(value)
    return False


def timed(function, data):
    start = perf_counter()
    result = function(data)
    return result, perf_counter() - start


if __name__ == "__main__":
    for data in ([1, 2, 3, 2], [1, 2, 3]):
        print(data, has_duplicates_slow(data), has_duplicates_fast(data))
    for size in (5000, 10000, 20000):
        data = list(range(size))
        print(size, "slow:", timed(has_duplicates_slow, data),
              "fast:", timed(has_duplicates_fast, data))
