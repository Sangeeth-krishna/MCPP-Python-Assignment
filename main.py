import mymath
while True:
     print("\n1. Factorial")
     print("2. Check Prime")
     print("3. Reverse Number")
     print("4. Exit")
     choice = input("Enter choice (1-4): ")
     if choice == "4":
         print("Exiting!")
         break
     num = int(input("Enter a number: "))
     if choice == "1":
         print("Factorial:",mymath.fact(num))
     elif choice == "2":
         if mymath.is_prime(num):
             print("It is a prime number.")
         else:
             print("Not a prime number.")
     elif choice == "3":
         print("Reversed:", mymath.reverse_num(num))
     else:
         print("Invalid choice.")