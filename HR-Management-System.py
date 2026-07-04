def calc_bonuse(base_salary,performanxce_rate) :
    if performanxce_rate == 5 :
       bonue_percentage = 0.2 
    elif performanxce_rate == 3 or performanxce_rate == 4 :
         bonue_percentage = 0.1 
    else :
        bonue_percentage = 0.0
    
    return base_salary * bonue_percentage 
        
def calculat_tax(gross_salary) : 
        if gross_salary >= 7000 :
            tax_deduction= 0.15 
        elif gross_salary < 7000 and gross_salary > 3000 :
             tax_deduction =0.1 
        else :
            tax_deduction= 0.0 
            
            
        return gross_salary * tax_deduction


def main_hr_app() :
   employee_name = input(" please enter your name ")
   Department=input(" enter your departement ")
   base_salary=float(input("enter your base salary "))
   performance_rating=int(input("enter the rating between 1 and 5"))

   if performance_rating > 5 or performance_rating <0 :
    print(" thats number not allowed try again ")
    return
   bonuse= calc_bonuse(base_salary,performance_rating)
   gross_salary = base_salary + bonuse
   tax=calculat_tax(gross_salary)
   net_salary= gross_salary-tax

   print("/n"+"#"*40)
   print(f" dear ,{employee_name}")
   print(f"Department: {Department}")
   print("#"*40)
   print(f"Base_salary: {base_salary:.2f} EGP ")
   print(f"Earned Bouns: {bonuse:.2f} EGP ")
   print(f"Tax Deduction: {tax:.2f} EGP ")
   print("="*40)
   print(f" NET PAYABLE CASH: {net_salary:.2f} EGP")

main_hr_app()

