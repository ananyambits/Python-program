import graphics.rectangle
print("\nRECTANGLE")
graphics.rectangle.area(6, 3)
graphics.rectangle.perimeter(6, 3)

from graphics import circle
print("\nCIRCLE")
circle.area(5)
circle.perimeter(5)

from graphics.rectangle import area, perimeter
print("\nRECTANGLE USING FUNCTION IMPORT")
area(6, 3)
perimeter(6, 3)

from graphics.threeD_graphics import cuboid
print("\nCUBOID")
cuboid.area(6, 3, 4)
cuboid.perimeter(6, 3, 4)

from graphics.threeD_graphics.sphere import area, perimeter
print("\nSPHERE")
area(5)
perimeter(5)

