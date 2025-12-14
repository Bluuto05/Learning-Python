from drivers_license import DriversLicense


class DMV:
    def __init__(self, filename):
        self.filename=filename
        self.driverlist=[]
        self.data()
    
    def data(self):
        file=open(self.filename, "r")
        for line in file:
            data=line.strip().split(",")
            license=DriversLicense(int(data[0]), data[1], data[2], int(data[3]), data[4], data[5]) #SOMETHING IS WRONG HEREE
            self.driverlist.append(license)
        return

    def print_all(self):
        if not self.driverlist:
            print("No records found") #error catch
            
        for driver in sorted(self.driverlist):
            print(driver)
    
    def print_unregistered(self):
        if not self.driverlist:
            print("No records found") #error catch
            
        for driver in self.driverlist:
            if driver.voter == "N":
                print(driver)
    
    def age_range(self, min_age, max_age):
        if not self.driverlist:
            print("No records found") #error catch
        for driver in self.driverlist:
            if max_age>driver.age>min_age:
                print(driver)
            
    def out_of_state(self):
        if not self.driverlist:
            print("No records found") #error catch
        for driver in self.driverlist:
            if driver.state != "KS":
                print(driver)

    def print_menu(self):
        print()
        print("Select Menu Option")
        print("1) Print all Drivers Info, sorted by drivers license number")
        print("2) Print all unregistered voters")
        print("3) Print all drivers within age range")
        print("4) Print all out of state drivers (outside KS)")
        print("5) Quit")

    def get_choice(self):
        while True:
            try:
                uChoice =int(input("Enter your choice: "))
                if 1<=uChoice <=5:
                    return uChoice
                else:
                    print("ERROR: Please enter a number between 1 & 5.")
            except ValueError:
                print("ERROR: Please enter a number")

    def get_age(self):
        while True:
            try:
                age=int(input("Enter age: "))
                if 16<=age<=100:
                    return age
                else:
                    print("ERROR: Please enter an age between 16 & 100.")
            except ValueError:
                print("ERROR: Please enter a number") #error catch
    
    def run(self):
        self.print_menu()
        uNUM=self.get_choice()
        while uNUM !=5:
            if uNUM==1:
                self.print_all()
                self.print_menu()
                uNUM=self.get_choice()

            elif uNUM==2:
                self.print_unregistered()
                self.print_menu()
                uNUM=self.get_choice()

            elif uNUM==3:
                self.age_range(self.get_age(),self.get_age())
                self.print_menu()
                uNUM=self.get_choice()

            elif uNUM==4:
                self.out_of_state()
                self.print_menu()
                uNUM=self.get_choice()

        if uNUM==5:
            print('Goodbye!')
            print()
            exit()
                