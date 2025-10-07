from datetime import date

# Base class for all meeting rooms
class MeetingRoom:
    def __init__(self, room_id, capacity, floor_location):
        self.room_id = room_id
        self.capacity = capacity
        self.floor_location = floor_location

    def display_details(self):
        print(f"Room ID: {self.room_id}")
        print(f"Capacity: {self.capacity}")
        print(f"Floor: {self.floor_location}")


# Subclass for Zoom-enabled meeting rooms
class ZoomMeetingRoom(MeetingRoom):
    def __init__(self, room_id, capacity, floor_location, zoom_device_id, zoom_account_id):
        super().__init__(room_id, capacity, floor_location)
        self.zoom_device_id = zoom_device_id
        self.zoom_account_id = zoom_account_id

    def display_details(self):
        super().display_details()
        print(f"Zoom Device ID: {self.zoom_device_id}")
        print(f"Zoom Account ID: {self.zoom_account_id}")


# Class representing a single booking
class Booking:
    def __init__(self, employee_id, room_id, meeting_date, meeting_time, duration):
        self.employee_id = employee_id
        self.room_id = room_id
        self.meeting_date = meeting_date
        self.meeting_time = meeting_time
        self.duration = duration

    def display_booking(self):
        print(f"Employee ID: {self.employee_id}")
        print(f"Room ID: {self.room_id}")
        print(f"Date: {self.meeting_date}")
        print(f"Time: {self.meeting_time}")
        print(f"Duration: {self.duration} hours")


# Class to manage all bookings
class BookingManager:
    def __init__(self):
        # Dictionary with date as key and list of bookings as value
        self.bookings_by_date = {}

    def add_booking(self, booking):
        if booking.meeting_date not in self.bookings_by_date:
            self.bookings_by_date[booking.meeting_date] = []
        self.bookings_by_date[booking.meeting_date].append(booking)
        print(f"✅ Booking added for {booking.meeting_date}")

    def get_bookings_by_date(self, meeting_date):
        if meeting_date in self.bookings_by_date:
            print(f"\n📅 Bookings on {meeting_date}:")
            for b in self.bookings_by_date[meeting_date]:
                b.display_booking()
                print("-" * 30)
        else:
            print(f"No bookings found for {meeting_date}.")


# ---------------- Example Usage ----------------
if __name__ == "__main__":
    # Create rooms
    room1 = MeetingRoom("R101", 10, 2)
    room2 = ZoomMeetingRoom("R202", 8, 3, "ZD-55", "zoom@company.com")

    print("🔹 Room Details:")
    room1.display_details()
    print()
    room2.display_details()

    # Create booking manager
    manager = BookingManager()

    # Add bookings
    b1 = Booking("E001", "R101", "2025-10-07", "10:00 AM", 2)
    b2 = Booking("E002", "R202", "2025-10-07", "3:00 PM", 1)

    manager.add_booking(b1)
    manager.add_booking(b2)

    # Retrieve bookings by date
    manager.get_bookings_by_date("2025-10-07")