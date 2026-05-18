from Roomie.classPotentialRoomie import PotentialRoomie
from Roomie.classPlushie import Plushie
from Roomie.classFurniture import Furniture


# Potential Roomies
froggo = PotentialRoomie(name = "Froggo", power_lvl= 20, cuteness_lvl= 75, kind = "frog", catchphrase= "Quatcha!")
sugarglider = PotentialRoomie("Henry III",5, cuteness_lvl= 90, kind= "Sugarglider", catchphrase= "Shweee")
juan = PotentialRoomie("Juan", 100, kind= "Horse", cuteness_lvl= 3, catchphrase="Who dares disturb my sleep.")


#comparisons
print(sugarglider.cuter_than(juan))


# Plushies
angel = Plushie("Angel", 200, "Stitch-like", strengths=["Cuddleable", "Loyal", "Has your back", "Keeps every secret"], weaknesses=["not a great listener", "impatient"])
avena = Plushie("Avena", 50, "Bunny", strengths= ["great listener", "likes psychology", "patient", "looks realistic"], weaknesses= ["awkward shape to cuddle"])
# Furnitures
chair = Furniture("Chair", 100)
carpet = Furniture("Carpet", 20, 3)

print(chair.current_power())
print(carpet.current_power())

print(carpet.fight(chair))
