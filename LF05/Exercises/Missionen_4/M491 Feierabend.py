# CodeSwiftz
# Progress bar

import time


def progress_bar(total):
    for i in range(total + 1):
        bar = "\U0001F37A" * i + "⚪" * (total - i)
        print(f"\rloading: {bar} {i * 10}%", end="")
        time.sleep(0.3)


progress_bar(10)

print()

time.sleep(1)
print("Feierabend!")