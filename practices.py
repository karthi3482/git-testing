# PERSONAL LOAN APPROVAL
# age = int(input())
# income = int(input())
# score = int(input())
# existing_loan = input()

# if age < 21 or age > 60:
#     print("Rejected: age")
# elif income < 15000:
#     print("Rejected: income")
# elif score < 650:
#     print("Rejected: credit score")
# else:
#     if existing_loan == "no":
#         if score >= 750:
#             multiplier = 20
#         else:
#             multiplier = 12
#     else:
#         if score >= 750:
#             multiplier = 10
#         else:
#             multiplier = 5
#     limit = income * multiplier
#     print("Loan Approved")
#     print("Loan Amount:",limit)

# ATM WITHDRWAL
# balance = int(input())
# amount = int(input())
# if amount % 100 !=0:
#     print("Invalid amount")
# elif amount > balance:
#     print("insufficient balance")
# else:
#     print("Collect your cash")
#     print("Balance:",balance-amount)


# Assign Letter Grades
# def assign_grades(scores):
#     result = []
#     for score in scores:
#         if score >= 90:
#             grade = "A"
#         elif score >= 80:
#             grade = "B"
#         elif score >= 70:
#             grade = "C"
#         else:
#             grade = "F"
#         result.append(f"{score} : {grade}")
#     return result
# scores = [95, 85, 75, 60, 90]

# print(assign_grades(scores))

#Cinema Gate Entry
# age = int(input())
# ticket = input()
# row = input()
# print(age>=18 and ticket == "yes")
# print(age <12 or age >= 60)
# print(row=="A" or row=="B" or row=="C")

#perfect number:
# def is_perfect(n):
#     total=0
#     for i in range(1,n):
#         if n % i == 0:
#             total += i
#     return total == n
# print(is_perfect(28))
# print(is_perfect(6))
# print(is_perfect(12))

# Generate Collatz Sequence:
# def generate_collatz_sequence(n):
#     sequence = []

#     while n!= 1:
#         sequence.append(n)
#         if n%2==0:
#             n = n//2
#         else:
#             n = (n*3)+1
#     sequence.append(1)
#     return sequence
# print(generate_collatz_sequence(12))

#Harshad Number
# def is_harsad_number(n):
#     digit_sum = sum(int(digit) for digit in str(n))
#     if n % digit_sum == 0:
#         return True
#     else:
#         return False
# print(is_harsad_number(18))
# print(is_harsad_number(19))

#Weekly Step Tracker
# n = int(input())
# total_steps = 0
# goal_days = 0
# for i in range(n):
#     steps = int(input())
#     total_steps += steps
#     if steps >= 10000:
#         goal_days +=1
# print("Total steps: ",total_steps)
# print("Goal days: ",goal_days)

# Game Level Staircase
# n = int(input())
# for i in range(1,n+1):
#     print(" "*(n-i)+"#"*i)

# Lucky Draw prime tickets
# start = int(input())
# end = int(input())
# count = 0
# for num in range(start,end+1):
#     if num > 1:
#         is_prime = True
#         for i in range(2,int(num**0.5)+1):
#             if num % i == 0:
#                 is_prime = False
#                 break
#         if is_prime:
#             print(num)
#             count +=1
# if count > 0:
#     print("Winners",count)
# else:
#     print("No Winners")

# Signup Username Maker
# name = input()
# revised_name = name.strip()
# username = revised_name.lower().replace(" ","_")
# Welcome = username.title()
# print("Username:",username)
# print(f"Welcome,{Welcome}!")

#Phone Number masking
# number = input()
# phone = number.replace(" ","").replace("_","")
# if phone.startswith("+91"):
#     phone = phone[3:]
# if len(phone) == 10 and phone.isdigit():
#     masked = phone[:2]+"******"+phone[-2:]
#     print(masked)
# else:
#     print("Invalid number")

#Password Strength Checker
# At least 8 characters.
# At least one capital letter.
# At least one small letter.
# At least one digit.
# At least one special character (not a letter and not a digit).
# Does not contain the username, ignoring case.
# username = input()
# password = input()
# error = []
# if len(password) < 8:
#     error.append("At least 8 characters.")
# if not any(chr.isupper() for chr in password):
#     error.append("Needs a capital letter")
# if not any(chr.islower() for chr in password):
#     error.append("Needs a small letter")
# if not any(chr.isdigit() for chr in password):
#     error.append("Needs a digit")
# if not any(not chr.isalnum() for chr in password):
#     error.append("Needs a special character")
# if username.lower() in password.lower():
#     error.append("Must not contain the username")

# if error:
#     print("Weak password")
#     for i in error:
#         print(i)
# else:
#     print("Strong Password")

#Move Zeros
# def movezeros(num):
#     index = 0
#     for i in range(len(num)):
#         if num[i] != 0:
#             num[index] = num[i]
#             index +=1
#     while index < len(num):
#         num[index] = 0
#         index +=1
# num = [0, 1, 0, 3, 12]
# movezeros(num)
# print(num)

#Runs Per Over Summary
# n = int(input())
# Runs = []
# for i in range(n):
#     Runs.append(int(input()))
# print("Runs:",Runs)
# print("First over:",Runs[0])
# print("Last over:",Runs[-1])
# print("Overs",len(Runs))
# highest = sorted(Runs,reverse=True)[:3]
# print("Top 3:",highest)

# Class attendance correction
# n = int(input())
# names = []
# for i in range(n):
#     names.append(input())
# remove_name = input()
# position = int(input())
# new_name = input()

# if remove_name in names:
#     names.remove(remove_name)
#     print("Removed:",remove_name)
# else:
#     print("Not found:",remove_name)

# names.insert(position,new_name)

# if names:
#     popped_named = names.pop()
#     print("Popped:",popped_named)

# print(names)

# Subject Topper report
# def topper_report(names, marks):
#     totals = []
#     for m in marks:
#         totals.append(sum(m))

#     toppers = []
#     for j in range(3):
#         topper_index = 0
#         for i in range(1,len(names)):
#             if marks[i][j] > marks[topper_index][j]:
#                 topper_index = i
#         toppers.append((names[topper_index],marks[topper_index][j]))

#     rank = sorted(names,key=lambda name: totals[names.index(name)],reverse=True)
#     return(totals,toppers,rank)

# names = ['Charu', 'Asha', 'Bala']
# marks = [[70, 60, 100], [80, 70, 90], [60, 95, 80]]

# print(topper_report(names, marks))

#Lucky Coupen lookup
# def coupon_lookup(coupons, query):
#     count = coupons.count(query)
#     if query in coupons:
#         position = coupons.index(query)
#     else:
#         position = "Not found"
#     reverse = coupons[::-1]
#     middle = coupons[1:-1]
#     return (count,position,reverse,middle)
# output -> print(coupon_lookup((7, 3, 7, 9, 1), 7))

# WareHouse restick update
# def restock(inventory, restock_name, add):
#     found = False

#     for i in range(len(inventory)):
#         name,quantity,price = inventory[i]
#         if name == restock_name:
#             inventory[i] = (name,quantity + add, price)
#             found = True
#             break
#     values = []
#     for name, quantity, price in inventory:
#         values.append(quantity * price)

#     best_index = 0
#     for i in range(1,len(values)):
#         if values[i] > values[best_index]:
#             best_index = i

#     best_name = inventory[best_index][0]
#     best_value = values[best_index]

#     final = tuple(inventory)

#     return (found,values,best_name,best_value,final)

# inventory = [('Pen', 10, 5), ('Book', 4, 120), ('Bag', 2, 450)]

# print(restock(inventory, 'Book', 6))

#Group Anangrams

# def group_anagrams(strs: list[str]) -> list[list[str]]:
#     groups = {}

#     for word in strs:
#         key = ''.join(sorted(word))

#         if key not in groups:
#             groups[key] = []

#         groups[key].append(word)

#     result = list(groups.values())

#     for group in result:
#         group.sort()

#     result.sort()

#     return result
# strs = ['eat', 'tea', 'tan', 'ate', 'nat', 'bat']
# print(group_anagrams(strs))


# Find the majority element:
# def majority_element(nums: list[int]) -> int:
#     count= {}
#     for num in nums:
#         if num not in count:
#             count[num] = 0
#         count[num] += 1
#         if count[num] > len(nums) //2:
#             return num

# num1 = [3, 2, 3]
# print(majority_element(num1))

# Grocery price lookup
# def price_lookup(product_names, product_prices, query):
#     catalog = dict(zip(product_names,product_prices))
#     names = list(catalog.keys())
#     total = len(catalog)
#     if query in catalog:
#         result = catalog[query]
#     else:
#         result = query + "is not available"
#     return catalog,names,total,result

# product_names = ['Pen', 'Book', 'Bag'] 
# product_prices = [10, 120, 450] 
# query = 'Book'

# print(price_lookup(product_names,product_prices,query))

# College Election votes:
# def count_votes(ballots):
#     votes = {}
#     for candidate in ballots:
#         if candidate not in ballots:
#             votes[candidate] = 0
#         votes[candidate] += 1
#     winner = max(votes,key=votes.get)
#     winner_votes = votes[winner]
#     return votes, winner, winner_votes
# ballots1 = ['Asha', 'Ravi', 'Asha', 'Meena', 'Ravi', 'Asha']
# print(count_votes(ballots1))

# Library Desk register
# def run_desk(register, commands):
#     results = []

#     for action,title,copies in commands:
#         if action == "ISSUE":
#             if title not in register:
#                 results.append(f"Unknown book: {title}")
#             elif register[title]["total"] - register[title]["issued"] == 0:
#                 results.append(f"No copies left: {title}")
#             else:
#                 register[title]["issued"] += 1
#                 available = register[title]["total"] - register[title]["issued"]
#                 results.append(f"Issued: {title} (available: {available})")
#         elif action == "RETURN":
#             if title not in register:
#                 results.append(f"Unknown Book: {title}")
#             elif register[title]["issued"] == 0:
#                 results.append(f"Nothing to return: {title}")
#             else:
#                 register[title]["issued"] -= 1
#                 available = register[title]["total"] - register[title]["issued"]
#                 results.append(f"Returned: {title} (available: {available})")
        
#         elif action == "ADD":
#             if title in register:
#                 register[title]["total"] += copies
#                 results.append(f"Updated: {title} (total: {register[title]['total']})")

#             else:
#                 register[title] = {"total": copies, "issued": 0}
#                 results.append(f"Added: {title} (total: {copies})")

#     out_of_stock = []

#     for title in register:
#         available = register[title]["total"] - register[title]["issued"]

#         if available == 0:
#             out_of_stock.append(title)

#     return results, register, out_of_stock

# Event Registration check
# def check_registrations(names, query):
#     unique_names = set(names)
#     unique_count = len(unique_names)
#     duplicates = len(names) - unique_count
#     sorted_names = sorted(unique_names)
#     registered = query in unique_names
#     return unique_count, duplicates, sorted_names, registered

# names = ['Asha', 'Ravi', 'Asha', 'Meena', 'Dev', 'Ravi']
# query = 'Meena'
# print(check_registrations(names, query))

# Two Batch Comparison:
# def compare_batches(python_names, sql_names):
#     python_set = set(python_names)
#     sql_set = set(sql_names)

#     both = sorted(python_set.intersection(sql_set))
#     only_python = sorted(python_set.difference(sql_set))
#     only_sql = sorted(sql_set.difference(python_set))
#     total = len(python_set.union(sql_set))
#     exactly_one = len(python_set.symmetric_difference(sql_set))
#     return both, only_python, only_sql, total, exactly_one

# python = ['Asha', 'Ravi', 'Meena', 'Dev']
# sql = ['Ravi', 'Kiran', 'Dev', 'Zoya', 'Zoya']
# print(compare_batches(python,sql))

#Shop bill with discount
# def item_total(price, quantity):
#     return price * quantity
# def apply_discount(amount, percent=10):
#     discount = amount * percent // 100
#     return amount - discount
# def shop_bill(price, quantity, coupon):
#     subtotal = item_total(price, quantity)
#     return [subtotal, apply_discount(subtotal), apply_discount(subtotal,coupon)]
# price = 250
# quantity = 4
# coupon = 25
# print(shop_bill(price,quantity,coupon))

#Student report functions:
# def calculate_stats(m1, m2, m3):
#     total = m1+m2+m3
#     average = total // 3
#     return total, average
# def get_grade(average):
#     if average >= 90:
#         return "A"
#     elif average >= 75:
#         return "B"
#     elif average >= 50:
#         return "C"
#     else:
#         return "F"
# def has_passed(m1, m2, m3, pass_mark=35):
#     return m1 >= pass_mark and m2 >= pass_mark and m3 >= pass_mark
# def final_status(m1, m2, m3, pass_mark=35):
#     total, average = calculate_stats(m1,m2,m3)
#     grade = get_grade(average)
#     if has_passed(m1, m2, m3, pass_mark) and grade != "F":
#         return f"passed with grade {grade}"
#     return "Fail"

# def student_report(name, m1, m2, m3):
#     total, average = calculate_stats(m1, m2, m3)
#     grade = get_grade(average)
#     status = final_status(m1, m2, m3)
#     strict = final_status(m1, m2, m3, pass_mark=50)
#     return [name, total, average, grade, status, strict]
# report = student_report("Asha",80,45,70)
# print(report)

#fibonacci series
# def fibo(n):
#      if n<=1:
#          return n
#      else:
#          return fibo(n-1)+fibo(n-2)

# number = int(input("Enter the number:"))
# for i in range(number):
#     print(fibo(number))

# def fib(n: int) -> int:
#     if n <= 1:
#         return n
#     a = 0
#     b = 1
#     for i in range(2, n + 1):
#         c = a + b
#         a = b
#         b = c
#     return b
# number = int(input())
# print(fib(number))

#Cart total with GST
# def cart_total(*prices):
#     return sum(prices)
# add_gst = lambda amount: amount + amount * 18 // 100
# def cart_report(prices):
#     total = cart_total(*prices)
#     return [len(prices), total, add_gst(total)]
# a = cart_report([120,80,50])
# print(a)

#Recursive helpers with call counter:
# calls = 0
# def digit_sum(n):
#     global calls
#     calls += 1
#     if n < 10:
#         return n
#     else:
#         return n % 10 + digit_sum(n // 10)

# def power(base, exp):
#     global calls
#     calls += 1
#     if exp == 0:
#         return 1
#     else:
#         return base * power(base,exp-1)

# def recursion_report(n, base, exp):
#     digits = digit_sum(n)
#     result = power(base, exp)
#     return [digits, result, calls]

# a = recursion_report(12345, 2, 10)
# print(a)

# Flatten a Matrix
# def flatten_matrix(matrix):
#     result = []
#     for row in matrix:
#         for item in row:
#             result.append(item)
#     return result
# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# print(flatten_matrix(matrix))

#label each number Even or odd
# def label_evens_odds(numbers):
#     result = []
#     for index, value in enumerate(numbers):
#         if value % 2 == 0:
#             label = "even"
#         else:
#             label = "odd"
#         result.append(f"{index}:{value}:{label}")
#     return result

# a = label_evens_odds([3, 4, 7])
# print(a)

# Festival sales prices:
# def discount_all(prices):
#     return [price - price * 10 // 100 for price in prices]
# def prices_above(prices, limit):
#     return [price for price in prices if price > limit]
# def count_above(prices, limit):
#     return len([price for price in prices if price > limit])
# def sale_report(prices):
#     return [discount_all(prices), prices_above(prices, 500), count_above(prices, 500)]

# Aprices = [450, 800, 1200]
# print(sale_report(Aprices))

# Result sheet builder:
# def build_results(names, marks):
#     return {name : mark for name, mark in zip(names,marks)}

# def grade_sheet(results):
#     return {name : "Pass" if mark >= 40  else "Fail" for name, mark in results.items()}

# def distinction_list(results):
#     return [name for name,mark in results.items() if mark >= 75]

# def add_grace(results):
#     return {name : min(mark + 5, 100) for name, mark in results.items()}

# def result_sheet(names, marks):
#     results = build_results(names, marks)
#     return [results, grade_sheet(results), distinction_list(results), add_grace(results)]

# a = ['Asha', 'Ravi', 'Meena', 'Dev']
# b = [92, 38, 75, 100]
# print(result_sheet(a,b))

#Matrix Toolkit:
# def transpose(matrix):
#     return [[row[i] for row in matrix] for i in range(len(matrix[0]))]

# def even_values(matrix):
#     return [value for row in matrix for value in row if value % 2 == 0]

# def cells_above(matrix, threshold):
#     return [(i,j) for i, row in enumerate(matrix)
#             for j, value in enumerate(row) if value > threshold]

# def repeated_values(matrix):
#     values = [value for row in matrix for value in row]
#     return {value : values.count(value) for value in values if values.count(value) > 1}

# def matrix_toolkit(matrix, threshold):
#     return [transpose(matrix), even_values(matrix), cells_above(matrix, threshold), repeated_values(matrix)]
# a = [[1, 2, 3], [4, 5, 2]]
# b = 3
# print(matrix_toolkit(a,b))

# find the most frequent word
# from collections import Counter
# def most_common_word(words):
#     if not words:
#         return None
#     word_count = Counter(words)
#     word, count = word_count.most_common(1)[0]
#     return {"word" : word, "count": count}

# a = ["apple", "banana", "apple", "cherry", "apple", "banana"]
# print(most_common_word(a))

# Temperature log summary
# def summarize(readings):
#     count = len(readings)
#     total = sum(readings)
#     average = total // count
#     highest = max(readings)
#     lowest = min(readings)
#     ordered = sorted(readings,reverse=True)

#     return {
#         "Count" : count,
#         "total" : total,
#         "average" : average,
#         "highest" : highest,
#         "lowest" : lowest,
#         "ordered" : ordered
#     }

# a = summarize([31, 35, 28, 33])
# print(a)

#Tournament Leaderboard
# from functools import reduce

# def rank_players(players):
#     totals = map(lambda p : (p[0], sum(p[1])), players)
#     return sorted(totals, key= lambda x: (-x[1],x[0]))

# def rank_lines(ranked):
#     return [f"Rank {i} : {name} ({total})" for i, (name,total) in enumerate(ranked, start=1)]

# def top_scorer(players):
#     return max(((score, name) for name, scores in players for score in scores),key=lambda x: x[0])

# def consistent_players(players):
#     consistent = filter(lambda p: min(p[1]) >= 50, players)
#     return list(map(lambda p: p[0], consistent))

# def team_code(ranked):
#     return reduce(lambda a, b: a + b[0][0], ranked, "")

# def average_total(players):
#     totals = list(map(lambda p: sum(p[1]), players))
#     return sum(totals) // len(totals)

# def run_tournament(players):
#     ranked = rank_players(players)
#     return [
#         rank_lines(ranked),
#         top_scorer(players),
#         consistent_players(players),
#         team_code(ranked),
#         average_total(players),
#     ]

# a = [('Asha', [80, 70, 90]), ('Ravi', [98, 20, 60]), ('Meena', [60, 65, 70])]
# print(run_tournament(a))

# Round Table Order
# import math

# def circle_area(radius):
#     return math.pi*radius**2

# def circumference(radius):
#     return 2*math.pi*radius

# def cloth_needed(radius):
#     return math.ceil(circle_area(radius))

# def box_side(radius):
#     return math.ceil(2*radius)

# def table_report(radius):
#     return [
#         round(circle_area(radius), 2),
#         round(circumference(radius), 2),
#         cloth_needed(radius),
#         box_side(radius),
#     ]
# rad = 2.5
# print(table_report(rad))

# Reproducable Dice Game
# import random

# def roll_dice(seed, n, sides):
#     random.seed(seed)
#     rolls = []
#     for i in range(n):
#         roll = int(random.random()*sides)+1
#         rolls.append(roll)
#     return rolls

# def face_counts(rolls, sides):
#     counts = {}
#     for face in range(1,sides+1):
#         counts[face] = rolls.count(face)
#     return counts

# def most_common_face(counts):
#     return min(counts, key = lambda face: (-counts[face],face))

# def roll_total(rolls):
#     return sum(rolls)

# def is_repeatable(seed, n, sides, rolls):
#     new_rolls = roll_dice(seed, n, sides)
#     return new_rolls == rolls

# def play_dice(seed, n, sides):
#     rolls = roll_dice(seed, n, sides)
#     counts = face_counts(rolls, sides)
#     return [
#         rolls,
#         counts,
#         most_common_face(counts),
#         roll_total(rolls),
#         is_repeatable(seed, n, sides, rolls),
#     ]

# seed = 7
# n = 3
# sides = 2
# print(play_dice(seed,n,sides))

#Loan EMI and due dates
# import math
# import datetime
# import calendar

# def loan_summary(principal, rate, months):
#     if rate == 0:
#         emi = math.ceil(principal/months)
#     else:
#         r = rate/12/100
#         growth = math.pow(1+r,months)
#         emi = math.ceil(principal*r*growth/(growth-1))
#     total = emi*months
#     interest = total - principal
#     return (emi,total,interest)

# def add_months(start, k):
#     month_index = start.month-1+k
#     year = start.year + month_index//12
#     month = month_index % 12+1
#     day = min(start.day,calendar.monthrange(year,month)[1])
#     return datetime.date(year,month,day)

# def format_date(d):
#     return d.strftime("%d %b %Y")

# def weekday_name(d):
#     return d.strftime("%A")

# def days_between(start, end):
#     return (end - start).days

# def loan_schedule(principal, rate, months, year, month, day):
#     start = datetime.date(year, month, day)
#     last = add_months(start, months)
#     dues = [format_date(add_months(start, k)) for k in range(1, months + 1)]
#     return [
#         loan_summary(principal, rate, months),
#         dues,
#         weekday_name(last),
#         days_between(start, last),
#     ]

# principal = 120000
# rate = 12
# months = 3
# year = 2026
# month = 10
# day = 12
# print(loan_schedule(principal,rate,months,year,month,day))

#Safe Division Calculator:
# def divide_pairs(pairs):
#     lines = []
#     attempts = 0
#     successful = 0
#     failed = 0

#     for a, b in pairs:
#         try:
#             num1 = int(a)
#             num2 = int(b)
#             result = num1 // num2

#         except ValueError:
#             lines.append("Invalid number")
#             failed += 1

#         except ZeroDivisionError:
#             lines.append("Cannot divide by zero")
#             failed += 1

#         else:
#             lines.append(f"Result: {result}")
#             successful += 1

#         finally:
#             attempts += 1

#     return (lines, attempts, successful, failed)


# pair = [('10', '3'), ('8', '0'), ('x', '2'), ('-9', '2')]
# print(divide_pairs(pair))

#Marks Entry Validator
# def validate_mark(text):
#     try:
#         mark = int(text)
#     except ValueError:
#         raise ValueError("Mark must be a number")
#     if mark < 0 or mark > 100:
#         raise ValueError("Mark must be between 0 and 100")
#     return mark

# def check_entries(entries):
#     lines = []
#     valid = []
#     checked = 0
#     for entry in entries:
#         try:
#             mark = validate_mark(entry)
#         except ValueError as e:
#             lines.append(f"Rejected '{entry}': {e}")
#         else:
#             lines.append(f"Accepted: {mark}")
#             valid.append(mark)
#         finally:
#             checked += 1
#     return (lines,valid,checked)

# def average(marks):
#     if len(marks) == 0:
#         return "none"
#     return sum(marks) // len(marks)

# def check_marks(entries):
#     lines, valid, checked = check_entries(entries)
#     return [lines, valid, average(valid), checked]

# a = ['85', 'abc', '101', '-3', '100']
# print(check_marks(a))

# Notification Types:
# class Notification:
#     def __init__(self, message):
#         self.message = message

#     def send(self):
#         return f"Notification: {self.message}"

#     def info(self):
#         return f"Message length: {len(self.message)}"

# class EmailNotification(Notification):
#     def send(self):
#         return f"Email: {self.message}"

# class SmsNotification(Notification):
#     def send(self):
#         return f"SMS: {self.message}"

# def send_all(items):
#     lines = []
#     for kind, message in items:
#         if kind == "email":
#             item = EmailNotification(message)
#         elif kind == "sms":
#             item = SmsNotification(message)
#         else:
#             item = Notification(message)
#         lines.append(item.send())
#         lines.append(item.info())
#     return lines

# items = [('email', 'Welcome to Intellea'), ('sms', 'OTP 4821'), ('push', 'Hi')]
# print(send_all(items))

#Company payroll classes
# class Employee:
#     def __init__(self, name, base_salary):
#         self.name = name
#         self.base_salary = base_salary
#     def role(self):
#         return "Employee"
#     def monthly_pay(self):
#         return self.base_salary
#     def describe(self):
#         return f"{self.role()}: {self.name} earns {self.monthly_pay()}"

# class Manager(Employee):
#     def __init__(self, name, base_salary, team_size):
#         super().__init__(name,base_salary)
#         self.team_size = team_size
#     def role(self):
#         return "Manager"
#     def monthly_pay(self):
#         return super().monthly_pay() + (self.team_size * 1000)

# class Developer(Employee):
#     def __init__(self, name, base_salary, bug_fixes):
#         super().__init__(name,base_salary)
#         self.bug_fixes = bug_fixes
#     def role(self):
#         return "Developer"
#     def monthly_pay(self):
#         return super().monthly_pay() + (self.bug_fixes * 200)

# class Intern(Employee):
#     def role(self):
#         return "Intern"
#     def monthly_pay(self):
#         return super().monthly_pay() //2

# def total_payroll(staff):
#     total = 0
#     for person in staff:
#         total += person.monthly_pay()
#     return total

# def highest_paid(staff):
#     if not staff:
#         return None
#     highest = staff[0]
#     for person in staff:
#         if person.monthly_pay() > highest.monthly_pay():
#             highest = person
#     return highest.name

# def payroll_report(staff):
#     people = []
#     for entry in staff:
#         kind, name, base = entry[0], entry[1], entry[2]
#         if kind == "manager":
#             people.append(Manager(name, base, entry[3]))
#         elif kind == "developer":
#             people.append(Developer(name, base, entry[3]))
#         elif kind == "intern":
#             people.append(Intern(name, base))
#         else:
#             people.append(Employee(name, base))
#     lines = []
#     for person in people:
#         lines.append(person.describe())
#     return [lines, total_payroll(people), highest_paid(people)]

# staff = [('manager', 'Asha', 50000, 5), ('developer', 'Ravi', 40000, 10), ('intern', 'Meena', 10000), ('employee', 'Dev', 30000)]
# print(payroll_report(staff))

#Student Marks vault:

# class Student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.__marks = 0
#         self.set_marks(marks)

#     def set_marks(self, value):
#         if 0 <= value <= 100:
#             self.__marks = value
#             return True
#         else:
#             return False

#     def get_marks(self):
#         return self.__marks

#     def grade(self):
#         if self.__marks >= 90:
#             return "A"
#         elif self.__marks >= 75:
#             return "B"
#         elif self.__marks >= 50:
#             return "C"
#         else:
#             return "F"

# def run_student(name, start, commands):
#     student = Student(name, start)
#     lines = []
#     for command in commands:
#         if command[0] == "SET":
#             value = command[1]
#             if student.set_marks(value):
#                 lines.append(f"Marks updated to {student.get_marks()}")
#             else:
#                 lines.append(f"Invalid marks: {value}. Marks stay {student.get_marks()}")
#         elif command[0] == "GET":
#             lines.append(f"Marks: {student.get_marks()}")
#         else:
#             lines.append(f"Grade: {student.grade()}")
#     return [lines, hasattr(student, "marks"), hasattr(student, "_Student__marks")]

# Name = 'Asha'
# start = 72
# commands = [('GET',), ('SET', 95), ('GRADE',), ('SET', 120), ('GET',), ('SET', 49), ('GRADE',)]
# print(run_student(Name,start,commands))

# GYM Membership plans

# class Member:
#     def __init__(self, name, fee):
#         self.name = name
#         self.__fee = fee
#         self._visits = 0

#     def visit(self):
#         self._visits += 1

#     def get_visits(self):
#         return self._visits

#     def label(self):
#         return "Basic"

#     def monthly_bill(self):
#         return self.__fee

#     def describe(self):
#         return f"{self.label()} {self.name}: {self._visits} visits, bill {self.monthly_bill()}"


# class PremiumMember(Member):
#     def __init__(self, name, fee, trainer_fee):
#         super().__init__(name, fee)
#         self.trainer_fee = trainer_fee

#     def label(self):
#         return "Premium"

#     def monthly_bill(self):
#         total = super().monthly_bill() + self.trainer_fee

#         if self._visits >= 20:
#             total -= total // 10

#         return total


# class StudentMember(Member):
#     def __init__(self, name, fee, college):
#         super().__init__(name, fee)
#         self.college = college

#     def label(self):
#         return f"Student ({self.college})"

#     def monthly_bill(self):
#         discount = 300 if self._visits >= 10 else 100
#         return max(0, super().monthly_bill() - discount)


# def total_collected(members):
#     return sum(member.monthly_bill() for member in members)


# def most_visits(members):
#     if not members:
#         return None

#     top_member = members[0]

#     for member in members:
#         if member.get_visits() > top_member.get_visits():
#             top_member = member

#     return top_member.name

# def gym_report(members, visits):
#     people = []
#     by_name = {}
#     for entry in members:
#         kind, name, fee = entry[0], entry[1], entry[2]
#         if kind == "premium":
#             member = PremiumMember(name, fee, entry[3])
#         elif kind == "student":
#             member = StudentMember(name, fee, entry[3])
#         else:
#             member = Member(name, fee)
#         people.append(member)
#         by_name[name] = member
#     for name, times in visits:
#         for j in range(times):
#             by_name[name].visit()
#     lines = []
#     for member in people:
#         lines.append(member.describe())
#     return [lines, total_collected(people), most_visits(people)]

# members = [
#     ('premium', 'Asha', 1500, 2000),
#     ('student', 'Ravi', 1000, 'Anna University'),
#     ('basic', 'Meena', 800)
# ]

# visits = [
#     ('Asha', 12),
#     ('Ravi', 12),
#     ('Meena', 3),
#     ('Asha', 10)
# ]
# print(gym_report(members, visits))

#Shape Area printer
# class Shape:
#     def __init__(self, name):
#         self.name = name

#     def area(self):
#         return 0

#     def __str__(self):
#         return f"{self.name} with area {self.area()}"

# class Rectangle(Shape):
#     def __init__(self, width, height):
#         super().__init__("Rectangle")
#         self.width = width
#         self.height = height

#     def area(self):
#         return self.width * self.height

# class Square(Shape):
#     def __init__(self, side):
#         super().__init__("Square")
#         self.side = side

#     def area(self):
#         return self.side * self.side

# class Triangle(Shape):
#     def __init__(self, base, height):
#         super().__init__("Triangle")
#         self.base = base
#         self.height = height

#     def area(self):
#         return self.base * self.height // 2

# def total_area(shapes):
#     return sum(shape.area() for shape in shapes)

# def largest_shape(shapes):
#     if not shapes:
#         return None

#     largest = shapes[0]

#     for shape in shapes:
#         if shape.area() > largest.area():
#             largest = shape

#     return largest

# def shape_report(shapes):
#     objects = []
#     for entry in shapes:
#         if entry[0] == "rectangle":
#             objects.append(Rectangle(entry[1], entry[2]))
#         elif entry[0] == "square":
#             objects.append(Square(entry[1]))
#         else:
#             objects.append(Triangle(entry[1], entry[2]))
#     lines = []
#     for shape in objects:
#         lines.append(str(shape))
#     return [lines, total_area(objects), str(largest_shape(objects))]

# shapee = [('rectangle', 4, 3), ('square', 5), ('triangle', 6, 5)]
# print(shape_report(shapee))

#File Storage Report
# class TextFile:
#     def __init__(self, name, characters):
#         self.name = name
#         self.characters = characters

#     def size_kb(self):
#         return (self.characters + 999) // 1000

#     def __str__(self):
#         return f"[TEXT] {self.name}: {self.size_kb()} KB"

# class Photo:
#     def __init__(self, name, width, height):
#         self.name = name
#         self.width = width
#         self.height = height

#     def size_kb(self):
#         return self.width * self.height * 3 // 1000

#     def __str__(self):
#         return f"[PHOTO] {self.name} ({self.width}x{self.height}): {self.size_kb()} KB"

# class Video:
#     def __init__(self, name, seconds, quality):
#         self.name = name
#         self.seconds = seconds
#         self.quality = quality

#     def size_kb(self):
#         if self.quality == "HD":
#             return self.seconds * 500
#         elif self.quality == "SD":
#             return self.seconds * 200

#     def __str__(self):
#         return f"[VIDEO] {self.name} ({self.seconds}s {self.quality}): {self.size_kb()} KB"

# def total_kb(files):
#     return sum(file.size_kb() for file in files)

# def largest(files):
#     if not files:
#         return None

#     biggest = files[0]

#     for file in files:
#         if file.size_kb() > biggest.size_kb():
#             biggest = file

#     return biggest

# def storage_report(files):
#     items = []
#     for entry in files:
#         if entry[0] == "text":
#             items.append(TextFile(entry[1], entry[2]))
#         elif entry[0] == "photo":
#             items.append(Photo(entry[1], entry[2], entry[3]))
#         else:
#             items.append(Video(entry[1], entry[2], entry[3]))
#     lines = []
#     for item in items:
#         lines.append(str(item))
#     return [lines, total_kb(items), str(largest(items))]

# files = [('text', 'notes.txt', 4500), ('photo', 'trip.jpg', 1920, 1080), ('video', 'demo.mp4', 30, 'HD'), ('video', 'clip.mp4', 20, 'SD')]
# print(storage_report(files))

#Restaurant Menu and receipt
# class Item:
#     def __init__(self, name, base_price):
#         self.name = name
#         self.base_price = base_price

#     def price(self):
#         return self.base_price

#     def __str__(self):
#         return f"{self.name}: Rs {self.price()}"

# class Food(Item):
#     def price(self):
#         return super().price() + 5

# class Drink(Item):
#     def __init__(self, name, base_price, size):
#         super().__init__(name, base_price)
#         self.size = size

#     def price(self):
#         extra = {"S": 0, "M": 20, "L": 40}
#         return super().price() + extra[self.size]

#     def __str__(self):
#         return f"{self.name} ({self.size}): Rs {self.price()}"


# class Combo(Item):
#     def __init__(self, name, parts):
#         super().__init__(name, 0)
#         self.parts = parts

#     def price(self):
#         total = sum(part.price() for part in self.parts)
#         return total - total // 10

#     def __str__(self):
#         parts_text = ", ".join(str(part) for part in self.parts)
#         return f"{self.name} combo [{parts_text}]: Rs {self.price()}"


# class Order:
#     def __init__(self):
#         self.lines = []

#     def add(self, item, quantity):
#         self.lines.append((item, quantity))

#     def __str__(self):
#         rows = []
#         total = 0

#         for item, quantity in self.lines:
#             amount = item.price() * quantity
#             total += amount
#             rows.append(
#                 f"{quantity} x {item.name}: Rs {amount}"
#             )

#         rows.append(f"Total: Rs {total}")

#         return "\n".join(rows)

# def menu_receipt(entries, orders):
#     menu = {}
#     menu_lines = []
#     for entry in entries:
#         kind, name = entry[0], entry[1]
#         if kind == "food":
#             item = Food(name, entry[2])
#         elif kind == "drink":
#             item = Drink(name, entry[2], entry[3])
#         else:
#             parts = []
#             for part_name in entry[2]:
#                 parts.append(menu[part_name])
#             item = Combo(name, parts)
#         menu[name] = item
#         menu_lines.append(str(item))
#     order = Order()
#     for name, quantity in orders:
#         order.add(menu[name], quantity)
#     return [menu_lines, str(order)]

# entries = [('food', 'Burger', 100), ('drink', 'Cola', 40, 'M'), ('combo', 'Meal', ['Burger', 'Cola']), ('combo', 'Party', ['Meal', 'Meal', 'Burger'])]
# orders = [('Meal', 2), ('Burger', 1), ('Party', 1)]
# print(menu_receipt(entries,orders))

#Ticket Number Iterator:
# class TicketRange:
#     def __init__(self, start, stop, step):
#         self.current = start
#         self.stop = stop
#         self.step = step

#     def __iter__(self):
#         return self

#     def __next__(self):
#         if self.current >= self.stop:
#             raise StopIteration

#         value = self.current
#         self.current += self.step

#         return value

# def ticket_stats(tickets):
#     numbers = []

#     for ticket in tickets:
#         numbers.append(ticket)

#     count = len(numbers)
#     total = sum(numbers)

#     return (numbers, count, total)

# def run_tickets(start, stop, step):
#     tickets = TicketRange(start, stop, step)
#     numbers, count, total = ticket_stats(tickets)
#     own_iterator = iter(tickets) is tickets
#     stopped = False
#     try:
#         next(tickets)
#     except StopIteration:
#         stopped = True
#     return [numbers, count, total, own_iterator, stopped]

# start = 100
# stop = 110
# step = 2
# print(run_tickets(start, stop, step))

# #Log Stream Processor
# def clean(lines):
#     for line in lines:
#         line = line.strip()

#         if line:
#             yield line


# def only_errors(lines):
#     for line in lines:
#         if line.startswith("ERROR"):
#             yield line


# def numbered(lines):
#     count = 1

#     for line in lines:
#         yield f"{count}. {line}"
#         count += 1


# def first_n(items, n):
#     if n <= 0:
#         return

#     count = 0

#     for item in items:
#         yield item
#         count += 1

#         if count >= n:
#             return

# def run_pipeline(log_lines, wanted):
#     reads = 0

#     def source():
#         nonlocal reads
#         for text in log_lines:
#             reads = reads + 1
#             yield text

#     errors = only_errors(clean(source()))
#     result = []
#     for line in numbered(first_n(errors, wanted)):
#         result.append(line)
#     return [result, reads]

# Summing and Averaging a List of Numbers
# import numpy as np
# def total_and_average(values):
#   arr = np.array(values)
#   if len(arr) == 0:
#     return {"total" : 0, "average" : 0.0}
#   return {"total" : np.sum(arr).item(), "average" : np.mean(arr).item()}


