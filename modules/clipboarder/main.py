import sys
import pyperclip

print(sys.argv)
data = ""
if len(sys.argv) > 1:
    data = sys.argv[1]

pyperclip.copy(data)