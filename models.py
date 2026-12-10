
import re
import math


# 1. Custom Exception
class InvalidStatusError(Exception):
    pass


# 2. Base Parcel Class
class Parcel:

    def __init__(self, parcel_id, sender, destination, weight_kg):

        # Validate parcel ID
        if not isinstance(parcel_id, str) or not re.fullmatch(r"VPS\d{4}", parcel_id):
            raise ValueError("Invalid parcel ID")

        # Validate sender
        if not isinstance(sender, str) or not sender.strip():
            raise ValueError("Sender cannot be empty")

        # Validate destination
        if not isinstance(destination, str) or not destination.strip():
            raise ValueError("Destination cannot be empty")

        # Validate weight
        if isinstance(weight_kg, bool) or not isinstance(weight_kg, (int, float)):
            raise ValueError("Weight must be a number")

        if not (0 < weight_kg <= 30):
            raise ValueError("Weight must be greater than 0 and at most 30 kg")

        # Store values
        self.parcel_id = parcel_id
        self.sender = sender.strip()
        self.destination = destination.strip()
        self.weight_kg = weight_kg

        # Initial status and history
        self.status = "BOOKED"
        self.history = ["BOOKED"]

    # Calculate billable weight
    def billable_kg(self):
        return max(1, math.ceil(self.weight_kg))

    # Move parcel to next status
    def advance(self):

        if self.status == "BOOKED":
            self.status = "IN_TRANSIT"

        elif self.status == "IN_TRANSIT":
            self.status = "OUT_FOR_DELIVERY"

        elif self.status == "OUT_FOR_DELIVERY":
            self.status = "DELIVERED"

        else:
            raise InvalidStatusError("Cannot advance parcel status")

        self.history.append(self.status)

    # Mark parcel as returned
    def mark_returned(self):

        if self.status not in ["IN_TRANSIT", "OUT_FOR_DELIVERY"]:
            raise InvalidStatusError("Cannot return parcel")

        self.status = "RETURNED"
        self.history.append(self.status)

    # Convert parcel details into dictionary
    def to_dict(self):

        return {
            "parcel_id": self.parcel_id,
            "sender": self.sender,
            "destination": self.destination,
            "service": self.service,
            "weight_kg": self.weight_kg,
            "charge": self.charge()
        }

    # Readable representation
    def __repr__(self):

        return (
            f"{self.__class__.__name__}"
            f"('{self.parcel_id}', '{self.destination}', "
            f"{self.weight_kg} kg, {self.status})"
        )


# 3. Standard Parcel Class
class StandardParcel(Parcel):

    service = "standard"

    def charge(self):
        return 40 + (20 * self.billable_kg())


# 4. Express Parcel Class
class ExpressParcel(Parcel):

    service = "express"

    def charge(self):
        return 60 + (30 * self.billable_kg())


# 5. Fragile Parcel Class
class FragileParcel(StandardParcel):

    service = "fragile"

    def charge(self):
        return super().charge() + 25


# 6. Factory Function
def make_parcel(parcel_id, sender, destination, weight_kg, service):

    service_name = str(service).strip().lower()

    parcel_classes = {
        "standard": StandardParcel,
        "express": ExpressParcel,
        "fragile": FragileParcel
    }

    if service_name not in parcel_classes:
        raise ValueError(f"Unknown service: {service_name}")

    parcel_class = parcel_classes[service_name]

    return parcel_class(parcel_id, sender, destination, weight_kg)


# 7. Hub Class
class Hub:

    def __init__(self, name):
        self.name = name
        self._parcels = {}

    # Add parcel to hub
    def add(self, parcel):

        if parcel.parcel_id in self._parcels:
            raise ValueError(f"Duplicate parcel id: {parcel.parcel_id}")

        self._parcels[parcel.parcel_id] = parcel

    # Find parcel using ID
    def find(self, parcel_id):
        return self._parcels.get(parcel_id)

    # Get parcels for a destination
    def parcels_for(self, destination):

        return [
            parcel for parcel in self._parcels.values()
            if parcel.destination == destination
        ]

    # Count parcels by status
    def count_by_status(self):

        counts = {}

        for parcel in self._parcels.values():
            status = parcel.status
            counts[status] = counts.get(status, 0) + 1

        return counts

    # Calculate total revenue
    def total_revenue(self):

        return sum(
            parcel.charge()
            for parcel in self._parcels.values()
            if parcel.status != "RETURNED"
        )

    # Return number of parcels
    def __len__(self):
        return len(self._parcels)

    # Allow iteration through parcels
    def __iter__(self):
        return iter(self._parcels.values())
