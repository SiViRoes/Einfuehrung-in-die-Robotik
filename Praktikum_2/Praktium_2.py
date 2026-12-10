# Aufgabe 1

preise={"typ1": 3.00, "typ2": 5.00, "typ3": 10.00}
einkauf = []
lagerbestand = {"typ1": 20, "typ2": 20, "typ3": 20}
einklaufswagen = []
ges = 0

def find_schraubentyp():
    
    op = True
    while (op):

        D = int(input("Bitte gebe die Maße der Schraube als ganze Zahl in mm an: D="))
        l = int(input("l="))
        maße = (D, l)

        if maße[0] <= 3 and maße[1] <= 20:
            print("Schraube vom Typ1.")
        elif 4 <= maße[0] <= 5 and 21 <= maße[1] <= 30:
            print("Schraube vom Typ2.")
        elif 7 <= maße[0] <= 20 and 31 <= maße[1] <= 50:
            print("Schraube vom Typ3.")
        else:
            print("Unbekannter Schraubentyp")

        op = bool(int(input("wollen Sie noch eine Schraube testen? (0=nein / 1=ja)")))

# Aufgabe 3
def preisermitt(schraubentyp):       #ermittelt den Preis der passenden Schraube
    
    if schraubentyp == None or schraubentyp == "":
        schraubentyp = input("Bitte geben Sie den gewünchten Schraubentyp zu Preisermittlung an: typ1, typ2, typ3:  ") 
    
    match schraubentyp:
        case "typ1":
            print(preise["typ1"],"€")
            return(preise["typ1"])
        case "typ2":
            print(preise["typ2"],"€")
            return(preise["typ2"])
        case "typ3":
            print(preise["typ3"],"€")
            return(preise["typ3"])
        case _:
            print("Nicht bekannt")


# Aufgabe 4
for i in range(0, 2):
    einkauf.append(preise[f"typ{i+1}"])
    ges += einkauf[i]
    i += 1
print(ges,"€")

#->
# Aufgabe 5
for i in range(0, 2):
    einkauf.append(preisermitt(f"typ{i+1}"))
    ges += einkauf[i]
    i += 1
print(ges,"€")

# Aufgabe 6
def einklaufen(auswahl = str(input("Welche Schraube wollen Sie erwerben?  typ1, typ2, typ3:  ")), 
    menge = int(input("Welche Menge dieser Schraube wollen Sie erwerben?  (ganze Zahl): "))):
    
    done = False
    while(not done):
        if(lagerbestand[auswahl] >= menge):
            lagerbestand[auswahl] -= menge
            print(f"Sie haben {menge} Schrauben vom {auswahl} dem Einklaufswagen hinzugefügt")
            print(f"Der Lagerbestand dieser Schraube beträgt jetzt {lagerbestand[auswahl]}")
            einklaufswagen.append(menge*preisermitt(auswahl))
            done = True
        else:
            print(f"Der Lagerbestand der Schraube {auswahl} ist zu gering! Er beträgt {lagerbestand[auswahl]}")
            menge = input(f"Bitte geben Sie die gewünschte Menge der Schraube vom {auswahl} ein (ganze Zahl): ")

# Aufgabe 7
def outchecken():
    ges = 0
    if(einklaufswagen.count < 1):
        print("Sie können nicht auschecken, weil Ihr Einkaufswagen leer ist.")
        print("Der Einkauf wird nun abgebrochen!")
        return

    for i in einklaufswagen:
        ges += einklaufswagen[i]

    zahlung = float(input(f"Schön!\nIhre Gesamtwarenwert beträgt: {ges}€.\n" +
                    "Geben Sie hier bitte ihre Zahlungssumme ein (Kaufmännisch gerundete Kommazahl): "))
    diff = zahlung - ges

    bezahlt = False
    while(not bezahlt):
        if (diff >= 0):
            print(f"Ihr Einkauf ist nun abgeschlossen!\nIhr Wechselgeld beträgt: {diff}€\n" +
                  "Vielen Dank und bis zum nächsten Mal bei ZockeAb!")
            bezahlt = True
        else:
            zahlung += float(print(f"Ihre Zahlung von {zahlung}€ genügt leider nicht.\n" +
                        f"Bitte geben Sie hier den Restbetrag {diff}€ zu Ihrem Einkaufswarengesamtwert {ges}€" +
                        "ein (Kaufmännisch gerundete Kommazahl): "))


def main():
    is_start = False
    
    print("Hallo und willkommen bei ZockeAb!\nWir sind der Schraubenexperte Ihres Vertrauens :)")
    print("Egal, ob wir an Ihnen oder für Sie herumschrauben, oder aber Schrauben heraussuchen undliefern sollen, " \
    "unsere Mitarbeiter sind mit ihrer Knarre immer bereit Ihnen zu helfen.")
    while(not is_start):
        try:
            choice = int(input("Wie können wir Ihnen behilflich sein? (wählen Sie eine Zahl):\n" \
                           "1. Gewünschten Schraubentyp für Sie herausfinden [1]\n"
                           "2. Preis für Ihren gewünschten Schraubentyp ausgeben [2]\n"
                           "3. Schrauben kaufen [3]\n"))
            is_start = True
        except:
            print("Ihre Eingabe war nicht nutzbar, bitte geben Sie eine der aufgelisteten Zahlen ein:")
            is_start = False
        

    in_process = True
    while(in_process):

        match choice:
            case 1:
                find_schraubentyp()
                continue
            case 2:
                preisermitt()
                continue
            case 3:
                einklaufen()
                outchecken()
        
        answered = False
        while(answered):
            try: 
                in_process = bool(int(input("Möchten Sie einen weitere Aktion tätigen? [1=ja, 0=nein]: ")))
                answered = in_process
            except:
                print("Ihre Eingabe war nicht nutzbar, bitte geben Sie eine der aufgelisteten Zahlen ein:")
            

main()
