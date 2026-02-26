def total_calc(bill_amount,tip):
    total=bill_amount*(1+0.01*tip)
    total=round(total,2)
    print(f'Please pay ${total}')

total_calc(58,35)