class apple:
    manufacturer = 'apple'
    company = 'Mac'

    def manufacture_details(self):
        print("manufacture details are {}".format(self.company))

class mac_book(apple):
    def __init__(self):
        self.year_of_manufacture = 2025
    
    def contact_details(self):
        print('this macbook was manufactured was on {} by {}'.format(self.year_of_manufacture,self.manufacturer))

macbook = mac_book()

macbook.contact_details()
macbook.manufacture_details()