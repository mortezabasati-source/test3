import random

def gissa_siffran_spel():
    """
    Ett enkelt spel där användaren ska gissa ett nummer.
    """
    print("Välkommen till 'Gissa Siffran'!")
    print("Jag tänker på ett nummer mellan 1 och 100.")

    hemligt_nummer = random.randint(1, 100)
    antal_gissningar = 0
    gissning = 0

    while gissning != hemligt_nummer:
        try:
            gissning_str = input("Din gissning: ")
            gissning = int(gissning_str)
            antal_gissningar += 1

            if gissning < hemligt_nummer:
                print("För lågt! Försök igen.")
            elif gissning > hemligt_nummer:
                print("För högt! Försök igen.")
            else:
                print(f"Grattis! Du gissade rätt nummer, {hemligt_nummer}, på {antal_gissningar} försök!")
        except ValueError:
            print("Ogiltig inmatning. Ange ett heltal.")

if __name__ == "__main__":
    gissa_siffran_spel()