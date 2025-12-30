'''scenario: Movie Theater Seat Booking Using a 2D Array(Numpy)
Problem Statement:
A movie theater has 10 rows and 8 columns. Each seat can either be available (0) or booked (1). You need to manage seat
reservations efficiently by:

Displaying the current seating chart
Allowing customrs to book a seat
Preventing double booking of the same seat
also find total number of seats booked and seats available
'''

import numpy as np

seats = np.zeros((10,8),dtype=int)
def display_seats():
    print("\n Seating chart (available (0) or booked(1))")
    print(seats)
def book_seat(row,col):
    if seats[row,col]==0:
        seats[row,col]==1
        print(f"seat({row},{col}) booked successful")
    else:
        print(f"seat({row},{col}) already booked")
display_seats()
book_seat(3,5)
display_seats()