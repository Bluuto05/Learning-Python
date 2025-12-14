class DriversLicense:
    def __init__(self,number,firstname,lastname,age,voter,state):
        self.number=number
        self.firstname=firstname
        self.lastname=lastname
        self.age=age
        self.voter=voter
        self.state=state
            
    def __lt__(self,otherlicense):
        #two DriverLicenses True if the left hand side has a smaller license number.
        if self.number < otherlicense.number:
            return True
        
    def __gt__(self,otherlicense):
        #two DriverLicenses True if the left hand side has a larger license number.
        if self.number >  otherlicense.number:
            return True
        
    def __le__(self,otherlicense):
        # two DriverLicenses True if the left hand side has a smaller or equivalent license number
        if self.number <= otherlicense.number:
            return True
        
    def __ge__(self, otherlicense):
        # two DriverLicenses True if the left hand side has a larger or equivalent license number
        if self.number >= otherlicense.number:
            return True
    def __eq__(self, otherlicense):
        #two DriverLicenses are equal if they have the same license number    
        if self.number == otherlicense.number:
            return True

    def __ne__(self, otherlicense):
        #two DriverLicenses are equal if they DO NOTT! have the same license number    
        if self.number != otherlicense.number:
            return True

    def __str__(self):
        # returns a string that contains all drivers license data a user-friendly, readable way (see below for format)
        return (f"{self.number}:{self.lastname}, {self.firstname} ({self.age}) {self.voter} in {self.state}")
        
    def __repr__(self):
        #returns a string that contains a string that could be used to recreate the Drivers License record
        ##<drivers license number>: <last name>, <first name> (<age>) <voting status> in <state>
        return (f"{self.firstname}, {self.lastname}, {self.age}, {self.voter}, {self.state}, {self.number}")
