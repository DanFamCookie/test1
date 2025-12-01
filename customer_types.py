# Write your independent Customer account type classes here
from classes import customer
from classes import video

class Customer_sx(customer):
    def __init__(self, id,account_type,first_name,last_name,current_video_rentals, max_rental):
        super().__init__(id,account_type,first_name,last_name,current_video_rentals)
        self.max_rental = 1
        

    #need to restrict this account type to only allow 1 max rental out at a time
    def standard_account(self):
        if self.current_video_rentals > self.max_rental:
            return f'Error: Based on Account type: {self.id} you must return a rental before checking out another.'


class Customer_px(customer):
    def __init__(self, id,account_type,first_name,last_name,current_video_rentals,max_rental):

        super().__init__(id,account_type,first_name,last_name,current_video_rentals)
        self.max_rental = 3
    #Premium account max rental 3 at a time 
    def premium_account(self):
        if self.current_video_rentals > self.max_rental:
            return f'Error: Based on Account type: {self.account_type} you must return a rental before checking out another.'


class Customer_sf(customer):
    def __init__(self, id,account_type,first_name,last_name,current_video_rentals,max_rental):

        super().__init__(id,account_type,first_name,last_name,current_video_rentals)
        self.max_rental = 1
    #Standard Family: max rental = 1 and cannot let rent out R movies
    def rent_video(self, video_rating):
        self.standard_account()
        if video_rating == "R":
            return f"Based on {self.account_type} you can not rent out Rated R movies"
        
class Customer_pf(customer):
    def __init__(self, id,account_type,first_name,last_name,current_video_rentals,max_rental):

        super().__init__(id,account_type,first_name,last_name,current_video_rentals)
        self.max_rental = 3
    #Premium Family max 3 and no rated R movies
    def rent_video(self, video_rating):
        self.standard_account()
        if video_rating == "R":
            return f"Based on {self.account_type} you can not rent out Rated R movies"