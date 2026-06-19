numbers = [10,20,30,40,50,60,70,80,90,100]

print("Maximum :", max(numbers))
print("Minimum :", min(numbers))
print("Average :", sum(numbers)/len(numbers))

numbers.sort()
print("Ascending :", numbers)

numbers.sort(reverse=True)
print("Descending :", numbers)

new_num = int(input("Enter new number : "))
numbers.append(new_num)

numbers.pop(0)

print("Updated List :", numbers)