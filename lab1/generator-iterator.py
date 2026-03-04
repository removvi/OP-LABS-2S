import time

def counter_generator(start=0):
    current = start
    while True:
        yield current
        current += 1


def consume_with_timeout(iterator, timeout_seconds):
    start_time = time.time()
    count = 0
    total = 0

    while time.time() - start_time < timeout_seconds:
        value = next(iterator)
        count += 1
        total += value

        avg = total / count
        print(f"Value: {value}, Average: {avg}")

        time.sleep(1)

    return count


if __name__ == "__main__":
    gen = counter_generator(1)
    generated = consume_with_timeout(gen, 7)
    print(f"Generated values: {generated}")
