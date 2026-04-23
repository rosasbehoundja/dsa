# Recursion functions are functions that call a copy of themselves in the processus of execution
def factorial(n : int)-> int:
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)

def fibonnacci(n : int) -> int:
    if n == 0 or n == 1 : 
        return 1
    else:
        return fibonnacci(n-1) + fibonnacci(n-2)
    
def TowerOfHanoi(numberOfDisks : int, startPeg : int = 1, endPeg : int = 3) -> None:
    if numberOfDisks:
        TowerOfHanoi(numberOfDisks-1, startPeg, 6-startPeg-endPeg)
        print(f"Move disk {numberOfDisks} from peg {startPeg} to peg {endPeg}")
        TowerOfHanoi(numberOfDisks-1, 6-startPeg-endPeg, endPeg)

def isArrayInSortedOrder(A : list) -> bool:
    """
    Given an array, check whetever the array is in sorted order using recursion
    """
    if len(A) <= 1:
        return True
    return A[0] <= A[1] and isArrayInSortedOrder(A[1:])