def total_calc(bill_amount, tip_perc=20):
    #define function to calculate the tip on bill
    total = bill_amount + bill_amount * tip_perc / 100
    total = round(total, 2)
    print("Please pay $", total, sep="")

# specify only bill_amount
# default value of tip percentage (20) is used
total_calc(150,20)