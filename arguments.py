import sys

print("Script name:", sys.argv[0])
if len(sys.argv) > 6:
    print("Sixth argument:", sys.argv[6])
else:
    print("Sixth argument: Not provided")

for args in sys.argv[1:]:
    print("Argument:", args)

if len(sys.argv) > 1:
    print("Arguments passed:", sys.argv[1:])
else:
    print("No arguments passed.")