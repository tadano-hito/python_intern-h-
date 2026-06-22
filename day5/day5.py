# def net_price (price, discount=0.05, tax=0.05):
#     return price * (1-discount) * (1+ tax)

# print(net_price(100,0.01))
# import time
# def count (end, start=0):
#     for i in range(start, end+1):
#         print(i)
#         time.sleep(.2)
#     print("done")
# count(10,3)

# def get_number (prefix, indicator, operatorcode, subscribernumber):
#     return f"{prefix} {indicator} {operatorcode} {subscribernumber}"

# phone_num= get_number(prefix=input("Enter the prefix (0): ") , indicator=input("Enter the indicator(3): "), operatorcode=input("Enter the operator code (12): "), subscribernumber=input("Enter the subscriber number (rest of the number) : "))
# print(phone_num)

def get_add(*abc):
    sum=0
    for x in abc:
        sum+=x
    return print(sum)
get_add(1,2,3,4,5)

def get_details(**kwargs):
    for key, value in kwargs.items():
        print(f"{key} : {value}")

get_details(name="John", age=30, city="New York")
