Temperature=str(input("Enter F or C value: "))
if Temperature.startswith("F"):
 f= float(Temperature.replace("F",""))
 '''f represents the input removing F, F is replaced with blank space, so it shows only the numaric value
 meaning if Temperature is F35, then f= 35'''
 to_celcius= (f - 32.0) * (5.0 / 9.0)
 print(f"Celcisu value is: {to_celcius:.2f}")
elif Temperature.startswith("C"):
 c= float(Temperature.replace("C"," "))
 to_farenheit= C * (9.0 / 5.0) + 32.0
 print(f"Farenheit value is: {to_farenheit:.2f}")
else: 
 print("Enter correct value")

