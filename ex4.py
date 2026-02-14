# A car is used for transporting people, goods & services
cars = 100

# Available seats in a car
space_in_a_car = 4

# Someone who drives a car
drivers = 30

# Other people in the car who are not drivers
passengers = 90

# Cars that are not in motion
cars_not_driven = cars - drivers

# Cars in motion
cars_driven = drivers

# Total car capacity in use
carpool_capacity = cars_driven * space_in_a_car

# Mean passengers in a car
average_passengers_per_car = passengers // cars_driven

print("There are", cars ,"cars available.")
print("There are only", drivers ,"drivers available.")
print("There will be", cars_not_driven ,"empty cars today.")
print("We can transport", carpool_capacity ,"people today.")
print("We have", passengers ,"to carpool today.")
print("We need to put about", average_passengers_per_car ,"in each car.")