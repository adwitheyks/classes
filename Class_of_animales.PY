class animals:
    def __init__(self,sound,limbs,skin,habitat,prey):
        self.sound = sound
        self.limbs = limbs
        self.skin = skin
        self.habitat = habitat
        self.prey = prey
    def eating(self):
        print("This animal hunts ", self.prey)
    def home(self):
        print("This animal lives in the", self.habitat)
    def features(self):
        print("This animal has", self.skin)
    def noise(self):
        print("This anime makes a", self.sound, "sound")
    def body(self):
        print("This animal has", self.limbs," limbs")

A1 = animals("roar",4, " yellow skin and black spots","Savamah","Deer")
A1.eating()
A1.home()
A1.body()
A1.features()
A1.noise()


class people:
    def __init__(self,age,height,weight,ethnicity,eyes,hair):
        self.age = age
        self.height = height
        self.weight = weight
        self.ethnicity = ethnicity
        self.eyes = eyes
        self.hair = hair
    def lifetime(self):
        print("This person is ",self.age," years old")
    def bodyheight(self):
        print("This person is ",self.height," tall")
    def bodymass(self):
        print("This person weights ",self.weight)
    def ethinic(self):
        print("This person is from ", self.ethnicity, " Ethinic backround")
    def eyecolour(self):
        print("This person's eyecolour is ",self.eyes)
    def haircolour(self):
        print("This person's haircolour is ",self.hair)

    
P1 = people(27,"165cm","85kg","Chinese","Green","Blonde")
P1.lifetime()
P1.bodyheight()
P1.bodymass()
P1.ethinic()
P1.eyecolour()
P1.haircolour()

class countries:
    def __init__(self,food,military,land,resources,monuments):
        self.food = food
        self.military = military
        self.land = land
        self.resources = resources
        self.monuments = monuments
    def cuisine(self):
        print("This countries is famous for ",self.food)
    def power(self):
        print("This country has a ",self.military)
    def landarea(self):
        print("This country is ",self.land,"big")
    def resouce(self):
        print("This country is valuable in ",self.resources)
    def landmarks(self):
        print("This country is famous for the ",self.monuments)

C1 = countries("Pasta","Strong military","250,000 sqkm","iron and gold","leaning tower of pisa")
C1.cuisine()
C1.power()
C1.landarea()
C1.resouce()
C1.landmarks()



class subjects:
    def __init__(self,material,skills,jobs):
        self.material = material
        self.skills = skills
        self.jobs = jobs
    def classwork(self):
        print("In this subject you would have to do ",self.material)
    def development(self):
        print("Doing this subject will build the skills of ",self.skills)
    def occupations(self):
        print("This subject can be usefull in applictaions for jobs like ",self.jobs)

S1 = subjects("Essays","Communication and Analyasis","Forensic linguist")
S1.classwork()
S1.development()
S1.occupations()


class cars:
    def __init__(self,size,capacity,horsepower,terrain):
        self.size = size
        self.capacity = capacity
        self.horsepower = horsepower
        self.terrain = terrain
    def car_size(self):
        print("This car is ",self.size)
    def car_capacity(self):
        print("This car can capacitate ", self.capacity)
    def speed(self):
        print("This car has ",self.horsepower)
    def terrain_adaptability(self):
        print("This car is fitting for ",self.terrain)


V1 = cars("narrow and long","4 people and 10kg of boot space","500 hp and a top speed of 250Mph","Tracks and racing")
V1.car_size()
V1.car_capacity()
V1.speed()
V1.terrain_adaptability()