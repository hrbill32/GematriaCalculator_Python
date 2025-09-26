from HebrewGematria import HebrewGematria

#finished, tested
def Main():
    str = input("Give input: ")
    try:
        gematria=HebrewGematria.Calculate(str)
        print(f"Hebrew gematria: {gematria}")
    except ValueError:
        print("Invalid input.")

Main()