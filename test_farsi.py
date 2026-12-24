import sys
print("Encoding:", sys.stdout.encoding)
print("Persian:", "سلام")
print("UTF8 test:", "سلام".encode("utf-8").hex())
