# class Garage:
#     def __init__(self):
#         self.cars = []
#         self.brands = ["something-1", "something-2"]
#         self.name = "Garage-1"

#     def __len__(self):
#         return len(self.cars)

#     def __getitem__(self, i):
#         return self.brands[i]

#     def __str__(self):
#         return f"Garage with {len(self)} cars."

#     def __repr__(self):
#         return f"<Garage {self.name}>"


# ford = Garage()

# print(repr(ford))

# print(ford.cars)

# # print(ford.__len__())
# # print(len(ford))

# # print(ford.__getitem__(0))
# # print(ford[0])

# print(ford)


# d = [{"a": 1, "b": 2, "c": 3}, {"a": 1, "b": 2, "c": 3}, {"a": 1, "b": 2, "c": 3}]
# list_dict = [ele.values() for ele in d]
# print(type(list_dict[0]))

# text = "something"
# print("oh hi there".find("i"))  # True


# somelist = [2, 2, 3, 3, 4, 4]
# new_list = []
# [new_list.append(ele) for ele in list if ele not in new_list]
# print(0 == True)

# new_list = (ele for ele in somelist)


# class PrimeGenerator:
#     def __init__(self, stop):
#         self.stop = stop
#         self.start = 2

#     def __next__(self):
#         for n in range(self.start, self.stop):
#             for x in range(2, n):
#                 if n % x == 0:  # not prime
#                     break
#             else:  # n is prime, because we've gone through the entire loop without having a non-prime situation
#                 self.start = (
#                     n + 1
#                 )  # next time we need to start from n + 1, otherwise we will be trapped on n
#                 return n  # return n for this round
#         raise StopIteration()  # this is what tells Python we've reached the end of the generator


# for i in range(2, 2):
#     print(i)

# print(isinstance("5", int))


# filter
# even_list = filter(lambda x: x % 2 == 0, range(10))
# print(list(even_list))


# somelist = int(1)
# print(type(somelist))
random_dict = {"a": 1, "b": 2, "c": 3}
random_list = (1, 2, 3)


# defined params
# def func(a, b, c):
#     print(a + b + c)


# func(*random_list)

# using * & **


# generic function def & call
# def func_(x, *args, **kargs):
#     print(x)
#     print(args)
#     print(kargs)


# func_(*random_list, **random_dict)


class MyList:
    def __init__(self, data):
        self.data = data

    def __len__(self):
        return len(self.data)

    def __getitem__(self, index):
        return self.data[index]

    def __setitem__(self, index, value):
        self.data[index] = value


obj = MyList([1, 2, 3])
for item in obj:  # Works because __getitem__ is defined
    print(item)

obj[2] = 10
print(list(obj))
