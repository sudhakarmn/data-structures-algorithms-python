class operating_system:
    name = 'MAC OS'
    multitasking = True

class Apple(operating_system):
    websie = 'www.apple.com'
    name = 'apple'

class mac_book(Apple):
    def __init__(self):
        if self.multitasking:
            print('This is a multitasking systm. visit {} for more details',format(self.websie))
            print("Name :", self.name)


macbook = mac_book()