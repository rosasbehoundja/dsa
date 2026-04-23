# Backtracking is a sort of recursion algorithm. It help explore all
# the possible set of options you get

def appendAtFront(x: str, L: list) -> list:
    return [x + element for element in L]


def bitStrings(n):
    if n == 0:
        return []
    elif n == 1:
        return ["0", "1"]
    else:
        return (appendAtFront("0", bitStrings(n-1)) + appendAtFront("1", bitStrings(n-1)))
