import drawLib
import svgwrite
def main() -> None:
    print("Program starting.")
    Dwg = svgwrite.Drawing()
    while True:
        print("Options:\n1 - Draw square\n2 - Draw circle\n3 - Save svg\n0 - Exit")
        choice = int(input("Your choice: "))
        if choice == 1:
            print("Insert square")
            left = float(input("- Left edge position: "))
            top = float(input("- Top edge position: "))
            side = float(input("- Side length: "))
            fill = input("- Fill color: ")
            stroke = input("- Stroke color: ")
            drawLib.drawSquare(Dwg, left, top, side, fill, stroke)
            print()
        elif choice == 2:
            print("Insert circle")
            centerX = float(input("- Center X coord: "))
            centerY = float(input("- Center Y coord: "))
            radius = float(input("- Radius: "))
            fill = float(input("- Fill color: "))
            stroke = float(input("- Stroke color: "))
            drawLib.drawCircle(Dwg, centerX, centerY, radius, fill, stroke)
            print()
        elif choice == 3:
            filename = input("Insert filename: ")
            print(f'Saving file to "{filename}"')
            proceed = input("Proceed (y/n)?: ")
            if proceed == "y":
                drawLib.saveSvg(Dwg, filename)
                print("Vector saved successfully!")
                print()
        elif choice == 0:
            print("Exiting program.")
            print()
            break
    print("Program ending.")
    return None
main()
