# Hospital Management System

## Description
This Python program simulates a basic hospital management system.  
The goal of this project is to demonstrate Object Oriented Programming concepts in Python.

## OOP Concepts Used
- **Inheritance**: `Patient` and `Doctor` inherit attributes and methods from `Person`
- **Encapsulation**: Private variables like `__patient_id`, `__balance`, and `__specialty` are hidden from direct access
- **Polymorphism**: The `describe()` method behaves differently in `Person`, `Patient`, and `Doctor`
- **Class Method**: `get_total_doctors()` keeps track of how many doctors are created
- **Static Method**: `validate_fee()` checks if an appointment fee is valid
- **Composition**: The `Appointment` class contains a `Patient` object and a `Doctor` object
- **Billing**: Patients can add funds and pay bills from their balance

## How to Run the Program
1. Install Python 3 on your computer
2. Open Command Prompt or Terminal
3. Go to the folder where the files are saved
4. Run this command:


## Author
Name: Austine Dev