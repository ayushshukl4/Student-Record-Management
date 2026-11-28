
import json
import os
from datetime import datetime

DATA_FILE = "donations.json"


class User:
    def __init__(self, user_id, name, contact, role):
        self.user_id = user_id
        self.name = name
        self.contact = contact
        self.role = role

    def to_dict(self):
        return self.__dict__


class Donation:
    def __init__(self, donation_id, donor_id, food_name,
                 quantity, location, available_until, contact):
        self.donation_id = donation_id
        self.donor_id = donor_id
        self.food_name = food_name
        self.quantity = quantity
        self.location = location
        self.available_until = available_until
        self.contact = contact
        self.status = "Available"
        self.volunteer_id = None

    def to_dict(self):
        return self.__dict__


class FoodDonationSystem:
    def __init__(self):
        self.users = {}
        self.donations = {}
        self.load_data()

    def save_data(self):
        data = {
            "users": {
                uid: user.to_dict()
                for uid, user in self.users.items()
            },
            "donations": {
                did: donation.to_dict()
                for did, donation in self.donations.items()
            }
        }

        with open(DATA_FILE, "w") as file:
            json.dump(data, file, indent=4)

    def load_data(self):
        if not os.path.exists(DATA_FILE):
            return

        try:
            with open(DATA_FILE, "r") as file:
                data = json.load(file)

            for uid, user in data.get("users", {}).items():
                self.users[uid] = User(**user)

            for did, donation in data.get("donations", {}).items():
                obj = Donation(
                    donation["donation_id"],
                    donation["donor_id"],
                    donation["food_name"],
                    donation["quantity"],
                    donation["location"],
                    donation["available_until"],
                    donation["contact"]
                )
                obj.status = donation["status"]
                obj.volunteer_id = donation["volunteer_id"]
                self.donations[did] = obj

        except (json.JSONDecodeError, KeyError, TypeError) as error:
            print("Data loading error:", error)

    def register_user(self, user_id, name, contact, role):
        if user_id in self.users:
            print("User ID already exists.")
            return

        if not all([user_id.strip(), name.strip(), contact.strip()]):
            print("All user details are required.")
            return

        if role not in ["Donor", "Volunteer", "Requester"]:
            print("Invalid role.")
            return

        self.users[user_id] = User(user_id, name, contact, role)
        self.save_data()
        print("User registered successfully.")

    def create_donation(self, donor_id, food_name, quantity,
                        location, available_until, contact):
        donor = self.users.get(donor_id)

        if not donor or donor.role != "Donor":
            print("Only registered donors can create donations.")
            return

        if not all([
            food_name.strip(), quantity.strip(),
            location.strip(), available_until.strip(),
            contact.strip()
        ]):
            print("All donation details are required.")
            return

        if not quantity.isdigit() or int(quantity) <= 0:
            print("Quantity must be a positive number.")
            return

        donation_id = "DON" + str(len(self.donations) + 1).zfill(3)

        while donation_id in self.donations:
            donation_id = "DON" + str(int(donation_id[3:]) + 1).zfill(3)

        donation = Donation(
            donation_id, donor_id, food_name, quantity,
            location, available_until, contact
        )

        self.donations[donation_id] = donation
        self.save_data()

        print("\nDonation Created Successfully!")
        print("Donation ID:", donation_id)
        print("Status:", donation.status)

    def view_available_donations(self):
        print("\nAVAILABLE DONATIONS")
        found = False

        for donation in self.donations.values():
            if donation.status == "Available":
                found = True
                self.display_donation(donation)

        if not found:
            print("No available donations.")

    def display_donation(self, donation):
        print("\nDonation ID:", donation.donation_id)
        print("Food:", donation.food_name)
        print("Quantity:", donation.quantity, "Meals")
        print("Location:", donation.location)
        print("Available Until:", donation.available_until)
        print("Status:", donation.status)

    def claim_donation(self, donation_id, volunteer_id):
        donation = self.donations.get(donation_id)
        volunteer = self.users.get(volunteer_id)

        if not donation:
            print("Donation not found.")
            return

        if not volunteer or volunteer.role != "Volunteer":
            print("Only registered volunteers can claim donations.")
            return

        if donation.status != "Available":
            print("Donation is not available for claiming.")
            return

        donation.status = "Claimed"
        donation.volunteer_id = volunteer_id
        self.save_data()

        print("Donation", donation_id, "successfully claimed.")
        print("Status: Claimed")
        print("Volunteer:", volunteer_id)

    def update_status(self, donation_id, new_status):
        donation = self.donations.get(donation_id)

        if not donation:
            print("Donation not found.")
            return

        allowed = {
            "Claimed": "Picked Up",
            "Picked Up": "Delivered"
        }

        if allowed.get(donation.status) != new_status:
            print("Invalid status progression.")
            return

        donation.status = new_status
        self.save_data()
        print("Donation status updated to:", new_status)


def main():
    system = FoodDonationSystem()

    while True:
        print("\n===== FOOD DONATION MANAGEMENT =====")
        print("1. Register User")
        print("2. Create Donation")
        print("3. View Available Donations")
        print("4. Claim Donation")
        print("5. Update Donation Status")
        print("6. View All Donations")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            uid = input("User ID: ")
            name = input("Name: ")
            contact = input("Contact: ")
            role = input("Role (Donor/Volunteer/Requester): ").title()
            system.register_user(uid, name, contact, role)

        elif choice == "2":
            donor_id = input("Donor ID: ")
            food = input("Food Name: ")
            quantity = input("Quantity (number of meals): ")
            location = input("Location: ")
            available = input("Available Until (e.g. 8:00 PM): ")
            contact = input("Contact Information: ")

            system.create_donation(
                donor_id, food, quantity,
                location, available, contact
            )

        elif choice == "3":
            system.view_available_donations()

        elif choice == "4":
            did = input("Donation ID: ")
            vid = input("Volunteer ID: ")
            system.claim_donation(did, vid)

        elif choice == "5":
            did = input("Donation ID: ")
            print("1. Picked Up")
            print("2. Delivered")
            status_choice = input("Choose status: ")

            if status_choice == "1":
                system.update_status(did, "Picked Up")
            elif status_choice == "2":
                system.update_status(did, "Delivered")
            else:
                print("Invalid choice.")

        elif choice == "6":
            for donation in system.donations.values():
                system.display_donation(donation)

        elif choice == "7":
            system.save_data()
            print("Records saved. Goodbye!")
            break

        else:
            print("Invalid menu choice.")


if __name__ == "__main__":
    main()
