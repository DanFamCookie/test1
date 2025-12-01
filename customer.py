# Write you Customer Class here
import csv

class Customer:
    def __init__(self, id,account_type,first_name,last_name,current_video_rentals):
        self.id = id 
        self.account_type = account_type
        self.first_name = first_name
        self.last_name = last_name
        self.current_video_rentals = current_video_rentals


    def __str__(self):
        return f"Customer(ID: {self.id}, Account Type: {self.account_type}, First Name: {self.first_name}, Last Name: {self.last_name}, Current Video Checked out: {self.current_video_rentals})"

    @classmethod
    def all_customers(cls):
        with open ('../data/customers.csv', 'r', encoding = 'utf-8') as f:
            reader = csv.DictReader(f)

            list_of_customer_dicts = list(reader)

        list_of_customers = []

        for customer_dict in list_of_customer_dicts:
            new_customer = cls(**customer_dict)

            list_of_customers.append(new_customer)

        return list_of_customers
    
all_customers_list = Customer.all_customers()
print("##Current Customers##")
for customer in all_customers_list:
    print(customer)