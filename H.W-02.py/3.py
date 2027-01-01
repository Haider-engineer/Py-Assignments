usd = float(input('Enter amount in USD: '))
rate = float(input('Enter exchange rate: '))

IQD = usd * rate

print('Amount in IQD =', format(IQD, ',.0f'))
