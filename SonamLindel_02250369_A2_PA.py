# ----------------------------------------
# Searching Algorithms Implementation
# Linear Search and Binary Search
# ----------------------------------------

def linear_search(student_ids, target):
    comparisons = 0 #Keeps track of how many comparisons the algorithm makes.
    for i, sid in enumerate(student_ids): # oops through each student ID in the list using enumerate(),which gives both: i: index (starting from 0) sid: the current student ID value
        comparisons += 1
        if sid == target: #Checks if the current ID matches the target. 
            return i + 1, comparisons  # If it does, return the position (1-indexed) and total comparisons made.
    return -1, comparisons


def binary_search(sorted_scores, target):
    low = 0 #Starting index of the search range.
    high = len(sorted_scores) - 1 #Ending index of the search range.
    comparisons = 0

    while low <= high: 
        comparisons += 1
        mid = (low + high) // 2
        if sorted_scores[mid] == target: #Checks if the middle element is the target.
            return mid + 1, comparisons #If found, returns the position (1-indexed) and total comparisons made.
        elif sorted_scores[mid] < target: #If the target is greater than the middle element, adjust the search range to the upper half.
            low = mid + 1
        else:
            high = mid - 1
    return -1, comparisons #if Target not found; return -1 and total comparisons made


def main():
    student_ids = [1001, 1005, 1002, 1008, 1003, 1010, 1004, 1009,
                   1007, 1012, 1014, 1011, 1013, 1015, 1016, 1017,
                   1018, 1019, 1020, 1006]

    sorted_scores = [45, 52, 58, 63, 67, 72, 75, 78, 82, 85,
                     88, 90, 92, 95, 98, 100, 104, 108, 110, 115]

    while True:
        print("\n=== Searching Algorithms Menu ===")
        print("1. Linear Search - Find Student ID")
        print("2. Binary Search - Find Score")
        print("3. Exit program") #Displays the menu options each time the loop runs.

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\nSearching in the list:", student_ids) #Displays the list of student IDs.
            target = int(input("Enter Student ID to search: "))
            pos, comps = linear_search(student_ids, target) #Calls the function linear_search() and saves: pos → found position comps → comparisons count
            if pos != -1: #If the position is valid (not -1), it means the ID was found.
                print(f"Result: Student ID {target} found at position {pos}")
            else:
                print("Student ID not found.") #Displays the result: whether found or not, and how many comparisons were made.
            print(f"Comparisons made: {comps}")

        elif choice == "2":
            print("\nSorted scores:", sorted_scores) #Shows the scores and asks which score to find.
            target = int(input("Enter score to search: "))
            pos, comps = binary_search(sorted_scores, target)#Calls the binary search function and stores results.
            if pos != -1:
                print(f"Result: Score {target} found at position {pos}")
            else:
                print("Score not found.")
            print(f"Comparisons made: {comps}")

        elif choice == "3":
            print("Thank you for using the search program!")
            break

        else:
            print("Invalid choice. Please enter 1-3.")

        cont = input("\nWould you like to perform another search? (y/n): ").lower()
        if cont != "y":
            print("Thank you for using the search program!")
            break


if __name__ == "__main__": # This line ensures that: The program runs only when executed directly, and not when imported as a module.
    main()
