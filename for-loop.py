
#Using list comprehension:

def list_years(start, end):
  return [year for year in range(start, end+1)]

print(list_years(1972, 1975))
# Should print [1972, 1973, 1974, 1975]

#For loop:
def odd_numbers(x, y):
    return [n for n in range(x, y) if n % 2 != 0]

print(odd_numbers(5, 15))
# Should print [5, 7, 9, 11, 13]
