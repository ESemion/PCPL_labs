from colorama import Fore, init
from lab_python_oop.rectangle import Rectangle
from lab_python_oop.circle import Circle
from lab_python_oop.square import Square


def main():
    init(autoreset=True)

    N = 7

    rect = Rectangle(N, N, "синего")
    circle = Circle(N, "зеленого")
    square = Square(N, "красного")

    print(Fore.BLUE + repr(rect))
    print(Fore.GREEN + repr(circle))
    print(Fore.RED + repr(square))


if __name__ == "__main__":
    main()
