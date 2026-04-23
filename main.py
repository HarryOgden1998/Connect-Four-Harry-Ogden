import sys

def DisplayHelp():
    print("Please provide the following 3 integer arguments:")
    print("     1. Number of Rows")
    print("     2. Number of Columns")
    print("     3. Winning Token Target")
    print('e.g. "python', sys.argv[0], '5 5 4"')

if len(sys.argv) != 4:
    print("Error: Incorrect number of arguments!")
    DisplayHelp()
    exit()

try:
    GridX = int(sys.argv[1])
    GridY = int(sys.argv[2])
    WinTarget = int(sys.argv[3])
except ValueError as e:
    print(e)
    DisplayHelp()
    exit()
except Exception:
    print("Something unexpected happened...")
    DisplayHelp()
    exit()

if GridX <= 0 or GridY <= 0 or WinTarget <= 0:
    print("Arguments must be greater than zero!")
    exit()

IsRunning = True
while IsRunning:
    
    input("Press Enter to continue...")

    IsRunning = False
