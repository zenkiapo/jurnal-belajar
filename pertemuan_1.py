print("smart", "milenial", "awsome", "visioner", "outstanding", sep="_", end="***")
print("smavo")

print("smart", "milenial", "awsome", "visioner", "outstanding", sep="\n")


import time

print("Loading...", end="", flush=True)

time.sleep(2)

print(" Done!")




for i in range(3, 0, -1):
    print(i, end=' ')  # No newline, so it stays stuck in the buffer
    time.sleep(1)
print("Go!")


for i in range(3, 0, -1):
    print(i, end=' ', flush=True)  # Forces immediate display
    time.sleep(1)
print("Go!")