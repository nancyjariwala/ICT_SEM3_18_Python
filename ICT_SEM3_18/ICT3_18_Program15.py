# -*- coding: utf-8 -*-
"""
Created on Fri Aug 22 10:07:40 2025

@author: DICT
"""


import pandas as pd

# Define the Car class
class Car:
    def __init__(self, brand, model, year, price, features):
        self.brand = brand
        self.model = model
        self.year = year
        self.price = price
        self.features = features

    def display_details(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Year: {self.year}")
        print(f"Price: ${self.price}")
        print(f"Features: {', '.join(self.features)}")
        print("-" * 40)


# Define the Showroom class
class Showroom:
    def __init__(self):
        # Using a list to store cars
        self.cars = []

    # View all cars
    def view_cars(self):
        if not self.cars:
            print("No cars available in showroom!")
        else:
            print("Cars available in the showroom:")
            for i, car in enumerate(self.cars, start=1):
                print(f"{i}. {car.brand} {car.model} (${car.price})")

    # Display details of a specific car
    def display_car_details(self, index):
        try:
            car = self.cars[index - 1]
            car.display_details()
        except IndexError:
            print("Invalid car number!")

    # Sell a car (remove from showroom)
    def sell_car(self, index):
        try:
            car = self.cars.pop(index - 1)
            print(f"Car {car.brand} {car.model} sold successfully!")
        except IndexError:
            print("Invalid car number! Cannot sell.")

    # Buy a car (add to showroom)
    def buy_car(self, brand, model, year, price, features):
        new_car = Car(brand, model, year, price, features)
        self.cars.append(new_car)
        print(f"Car {brand} {model} added to showroom.")


# --- Sample usage ---
if __name__ == "__main__":
    showroom = Showroom()

    # Add some cars initially
    showroom.buy_car("Toyota", "Camry", 2022, 30000, ["AC", "Sunroof", "Bluetooth"])
    showroom.buy_car("Honda", "Civic", 2021, 25000, ["AC", "Cruise Control", "Backup Camera"])
    showroom.buy_car("Tesla", "Model 3", 2023, 45000, ["Autopilot", "Electric", "Touchscreen"])

    while True:
        print("\n--- Car Showroom Menu ---")
        print("1. View available cars")
        print("2. Display car details")
        print("3. Sell a car")
        print("4. Buy a car")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            showroom.view_cars()
        elif choice == '2':
            showroom.view_cars()
            try:
                car_no = int(input("Enter car number to see details: "))
                showroom.display_car_details(car_no)
            except ValueError:
                print("Please enter a valid number!")
        elif choice == '3':
            showroom.view_cars()
            try:
                car_no = int(input("Enter car number to sell: "))
                showroom.sell_car(car_no)
            except ValueError:
                print("Please enter a valid number!")
        elif choice == '4':
            try:
                brand = input("Enter brand: ")
                model = input("Enter model: ")
                year = int(input("Enter year: "))
                price = float(input("Enter price: "))
                features = input("Enter features (comma-separated): ").split(",")
                features = [f.strip() for f in features]
                showroom.buy_car(brand, model, year, price, features)
            except ValueError:
                print("Invalid input! Year should be int, price should be float.")
        elif choice == '5':
            print("Exiting...")
            break
        else:
            print("Invalid choice! Please try again.")
