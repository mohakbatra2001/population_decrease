start_population = int(input("Enter starting population: "))
rate = float(input("Enter rate of population increase per year in decimal ex 0.1 for 10 percent: "))
year = int(input("Enter how many years back you wanna view the population: "))

print("Starting Population",start_population)
for i in range(year):
  start_population = start_population*(1+rate)**-1
  print(i+1, "year(s) back ->", int(start_population))
  
