# physics_calculator.py

import math

def kinetic_energy():
    print("\n--- Kinetic Energy (KE = ½ m v²) ---")
    m = float(input("Enter mass (kg): "))
    v = float(input("Enter velocity (m/s): "))
    ke = 0.5 * m * v**2
    print(f"Kinetic Energy = {ke:.3f} Joules\n")

def gravitational_potential_energy():
    print("\n--- Gravitational Potential Energy (PE = m g h) ---")
    m = float(input("Enter mass (kg): "))
    h = float(input("Enter height (m): "))
    g = 9.81
    pe = m * g * h
    print(f"Gravitational Potential Energy = {pe:.3f} Joules\n")

def ohms_law():
    print("\n--- Ohm's Law (V = I R) ---")
    I = float(input("Enter current (A): "))
    R = float(input("Enter resistance (ohms): "))
    V = I * R
    print(f"Voltage = {V:.3f} Volts\n")

def wave_speed():
    print("\n--- Wave Speed (v = f λ) ---")
    f = float(input("Enter frequency (Hz): "))
    lam = float(input("Enter wavelength (m): "))
    v = f * lam
    print(f"Wave Speed = {v:.3f} m/s\n")


def main():
    while True:
        print("PHYSICS FORMULA CALCULATOR")
        print("--------------------------")
        print("1. Kinetic Energy")
        print("2. Gravitational Potential Energy")
        print("3. Ohm's Law")
        print("4. Wave Speed")
        print("5. Ideal Gas Law")
        print("6. Quit")

        choice = input("Choose a formula (1-6): ")

        if choice == "1":
            kinetic_energy()
        elif choice == "2":
            gravitational_potential_energy()
        elif choice == "3":
            ohms_law()
        elif choice == "4":
            wave_speed()
        elif choice == "5":
            ideal_gas_law()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    main()
