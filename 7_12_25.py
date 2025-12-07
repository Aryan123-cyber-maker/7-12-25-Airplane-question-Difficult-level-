class Passenger:
    def __init__(self,name,id):
        self.name = name
        self.__id = id 
    def __str__(self):
        return f"Passenger Name: {self.name}, ID: {self.__id}"
    
class Seat:
    def __init__(self,seat_number):
        self.seat_number = seat_number
    def book(self, passenger):
        if self.seat_number >=1 and self.seat_number <= 100: 
            print(f"Seat {self.seat_number} booked for {passenger.name}")
        else:
            print("Invalid seat number")
    def cancel(self, passenger):
        print(f"Booking for seat {self.seat_number} cancelled for {passenger.name}")

class Flight:
    total_flights = 0
    def __init__(self,flight_number):
        self.flight_number = flight_number
    seat = [seat for seat in range(1,101)]
    def available_seats(self):
        available = len(self.seat)
        if  available > 0:
            print("Seats are available")
        else:
            print("No seats available")
    def book_seat(self,seat_number,passenger):
        if seat_number in self.seat:
            self.seat.remove(seat_number)
            seat = Seat(seat_number)
            seat.book(passenger)
        else:
            print("No more available seats")
    def get_total_flights():
        Flight.total_flights += 1

class InternationFlight(Flight):
    def __init__(self,flight_number,passport_required):
        super().__init__(flight_number)
        self.passport_required = passport_required
    def booking_method(self,seat_number,passenger,passport_required):
        if passport_required:
            self.book_seat(seat_number,passenger)
        else:
            print("Passport is required for international flights")

Flight1 = Flight("AI101")
Flight1.book_seat(20,Passenger("Aryan","A12345"))
Flight1.book_seat(20,Passenger("Aryan","A12345"))
Flight1.cancel_seat = Seat(20)
Flight1.book_seat(21,Passenger("Aryan","A12345"))
Flight.get_total_flights()
print(Flight1.total_flights)


