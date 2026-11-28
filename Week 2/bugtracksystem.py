'''print = input("Enter the project name: ")
print = input("Enter bug ID: ")
print = input("Enter bug description: ")''' 
#In short:
project_name = input("Enter project name:")
bug_ID = input("Enter bug ID: ")
bug_description = input("Enter bug description: ")
severty_score= int(input("Enter severy score: "))
hours= int(input("Enter fixing hours: "))
#severty 
severty= severty_score>=4
print(f"Enter bug severity code: {severty}")
Reproductivity= str(input("Enter reproductivity(Yes/no): "))
# estimated fixing hours
Est_hours= hours>8
print(f"Enter estimated hours:{Est_hours}")
#hourly rate
Hourly_rate = float(input("Enter hourly rate: "))
# calculate fixing cost
Est_fixing_cost= (Hourly_rate*hours) 
print(f"Estimated fixing time is:{Est_fixing_cost}") # to show the line and output as well
#calculate test time
Test_time = (hours*0.25)
print(f"Testing time is: {Test_time}")
# calculate total time + cost
total_time= hours+ Test_time
total_cost= Est_fixing_cost+ (Test_time*Hourly_rate)
print(f"Total dev time: {total_time}")
print(f"Total dev cost is: {total_cost}")
# budget check
exceed_budget= total_cost>1000
print(f"Exceeds budget: {exceed_budget}")
urgent_attention= severty
print(f"Take urgent step!{urgent_attention}")