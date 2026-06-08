#import libraries
import pandas as pd
import pywin as pw

#import data
midterm_data = pd.read_excel('midTermtestPython.xlsx')

#view data
pd.set_option('display.max_columns', None)
print(midterm_data)

#name columns as variables
quantity = midterm_data['quantity']
price = midterm_data['price']
print(quantity)
print(price)

#multiply variables
revenue = quantity * price
print(revenue)

#name new column
revenue = (price['price'] / quantity['quantity']).to_frame()
revenue = revenue.rename(columns = {0: 'revenue'})
print(revenue)

#total revenue by hospital
total_revenue = midterm_data[['hospital', 'revenue']].groupby('hospital').sum()
print(total_revenue)

#total quantity by hospital
total_quantity = midterm_data[['hospital', 'quantity']].groupby('hospital').sum()
print(total_quantity)

#calculate average ticket
average_ticket = (total_revenue['revenue'] / total_quantity['quantity']).to_frame()

#rename column
average_ticket = average_ticket.rename(columns = {0: 'Average Ticket'})
print(average_ticket)