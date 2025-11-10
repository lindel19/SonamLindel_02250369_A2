
# Sorting Algorithms Implementation
# Bubble Sort, Insertion Sort, Quick Sort
# ----------------------------------------

# Bubble Sort
def bubble_sort(names):
    n = len(names) #Stores the number of elements in the list names in the variable n.
    for i in range(n): #Outer loop: runs n times to ensure all elements are sorted. Each pass “bubbles” the largest element to the end.
        for j in range(0, n - i - 1): #Inner loop: compares adjacent elements up to the unsorted section of the list.
            if names[j] > names[j + 1]: #hecks if two neighboring names are out of alphabetical order.
                names[j], names[j + 1] = names[j + 1], names[j] #Swaps the two names if they’re in the wrong order.
    return names


# Insertion Sort
def insertion_sort(scores):
    for i in range(1, len(scores)): #Starts from the second element (index 1) because the first element is considered “sorted” initially.
        key = scores[i] #Stores the current value to be inserted (key) in the sorted portion.
        j = i - 1 #Starts comparing key with previous elements (moving left).
        while j >= 0 and scores[j] > key: #While the left-side elements are greater than key, move them one position right to make space.
            scores[j + 1] = scores[j] #Shifts elements right and decreases j to keep checking further left.
            j -= 1
        scores[j + 1] = key #Inserts the key value in its correct position inside the sorted portion.
    return scores


# Quick Sort
def quick_sort(prices, low, high, call_count): #Defines the recursive function quick_sort with: prices: list of book prices. low and high: range indices for sorting. call_count: a list with one number used to track how many recursive calls occur.
    if low < high:
        call_count[0] += 1 #call_count is a list so that its value can be modified inside the function
        pi = partition(prices, low, high) #Calls the partition function, which reorders elements around a pivot, returning the pivot’s correct index pi.
        quick_sort(prices, low, pi - 1, call_count)
        quick_sort(prices, pi + 1, high, call_count) #Recursively sorts the left and right halves of the pivot.
    return prices


def partition(arr, low, high): #Defines a helper function used by Quick Sort to rearrange elements around a pivot value.
    pivot = arr[high] #Chooses the last element as the pivot.
    i = low - 1 #i keeps track of where the “smaller” section ends.
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i] #If the current element is less than or equal to the pivot,increment i and swap so that smaller elements stay on the left.
    arr[i + 1], arr[high] = arr[high], arr[i + 1] #Places the pivot in its correct position between the two partitions.
    return i + 1


def main():
    student_names = ["Kado", "Bobchu", "Zamu", "Nado", "Lemo", "Chenga",
                     "Pema", "Sonam", "Dechen", "Karma", "Yeshi", "Jigme",
                     "Tshering", "Thinley", "Choden"]

    test_scores = [78, 45, 92, 67, 88, 54, 73, 82, 91, 59,
                   76, 85, 48, 93, 71, 89, 57, 80, 69, 62]

    book_prices = [450, 230, 678, 125, 890, 540, 320, 610, 275, 720,
                   410, 650, 800, 360, 505]

    while True:
        print("\n=== Sorting Algorithms Menu ===")
        print("1. Bubble Sort - Sort Student Names")
        print("2. Insertion Sort - Sort Test Scores")
        print("3. Quick Sort - Sort Book Prices")
        print("4. Exit program")

        choice = input("Enter your choice: ")

        if choice == "1": #If the user enters 1, it: Prints the unsorted names. Calls bubble_sort() on a copy of the list. Prints the sorted names alphabetically.
            print("\nOriginal:", student_names)
            sorted_names = bubble_sort(student_names.copy())
            print("Sorted:", sorted_names)

        elif choice == "2": #Prints the original scores, sorts them using insertion_sort(), and displays the sorted list.
            print("\nOriginal scores:", test_scores)
            print("Performing Insertion Sort...")
            sorted_scores = insertion_sort(test_scores.copy())
            print("Sorted scores:", sorted_scores)
            print("\nTop 5 Scores:")
            for i, score in enumerate(sorted_scores[-1:-6:-1], start=1):
                print(f"{i}. {score}") #Displays the top 5 scores by slicing the sorted list from the end (-1:-6:-1 gives the last 5 items in reverse order).

        elif choice == "3": #If the user enters 3: Prints unsorted book prices. Sets up call_count to track recursion.Calls quick_sort().Prints sorted prices and total number of recursive calls.
            print("\nOriginal prices:", book_prices)
            call_count = [0]
            sorted_prices = quick_sort(book_prices.copy(), 0, len(book_prices) - 1, call_count)
            print("Sorted prices:", sorted_prices)
            print("Recursive calls:", call_count[0])

        elif choice == "4":
            print("Thank you for using the sorting program!")
            break

        else:
            print("Invalid choice. Please enter 1-4.")

        cont = input("\nWould you like to perform another sort? (y/n): ").lower()
        if cont != "y":
            print("Kadrinchoe la for using the sorting program!")
            break


if __name__ == "__main__":
    main()
