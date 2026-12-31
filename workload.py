def checksum(n):
    acc = 0
    for i in range(n):
        acc = (acc * 33 + i) % 1000003
    return acc

if __name__ == "__main__":
    print(checksum(100000))
