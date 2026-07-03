1data = []

def input_data():
    global data
    data = list(map(int,input("enter numbers seperated by space:").split()))
    print("Data has been stored successfully!")

def summary():
    if len(data) == 0:
        print("No data available")
    else:
        print("---DATA SUMMARY---")
        print("Total elements:",len(data))
        print("Sum of all values:",sum(data))
        print("Minimum value:",min(data))
        print("Maximum value:",max(data))
        print("Average value:",sum(data)/len(data))
        print()

def factorial(n):
    if n == 0 or n == 1:
        return 1 
    return n * factorial(n-1)

def filter_data():
    if len(data) == 0:
        print("No data available")
    else:
        value = int(input("Enter a threshold value to filter out data above this value:"))
        result = list(filter(lambda x: x > value,data))
        print("Filtered Data:",result)
        print()

def sort_data():
    if len(data) == 0:
        print("No data available")
    else:
        print("Choose sorting option:")
        print("1.Ascending")
        print("2.Descending")
        ch = int(input("Enter your choice:"))

        if ch == 1:
            print("Sorted Data in Ascending order:",sorted(data))
        elif ch == 2:
            print("Sorted Data in Descending order:",sorted(data,reverse = True))
        else:
            print("Invalid choice")
        print()

def statistics():
    minimum = min(data)
    maximum = max(data)
    total = sum(data)
    average = total / len(data)

    return minimum,maximum,total,average

while True:
    print("=========DATA ANALYZER=========")
    print("1.Input Data")
    print("2.Display Summary")
    print("3.Find Factorial")
    print("4.Filter Data")
    print("5.Sort Data")
    print("6.Dataset Statistics")
    print("7.Exit")

    choice = int(input("Enter your choice:"))

    if choice == 1:
        input_data()

    elif choice == 2:
        summary()
    
    elif choice == 3:
        num=int(input("Enter a number:"))
        print("Factorial:",factorial(num))
        print()

    elif choice == 4:
        filter_data()
    
    elif choice == 5:
        sort_data()

    elif choice == 6:
        if len(data)==0:
            print("No data available")
        else:
            minimum,maximum,total,average=statistics()
            print("------Data statistics------")
            print("Minimum:",minimum)
            print("Maximum:",maximum)
            print("Sum:",total)
            print("Average:",average)
            print()

    elif choice == 7:
        print("Thank You!")
        break

    else:
        print("Invalid Choice")
