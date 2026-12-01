# 1. Tervitaja
# Küsi kasutaja nimi ja sünniaasta ( input() funktsioon).
# Arvuta ligikaudne vanus.
# Väljasta tulemus konsooli, nt "Tere, Mari! Sa oled umbes 34 aastat vana."
# 1.1 Kontrolli vanust

nimi = input("Mis su nimi on? ")
sünniaasta = int(input("Mis on sinu sünniaasta? "))

print(f"Tere {nimi} aastast {sünniaasta}.")

vanus = (2026 - int(sünniaasta))
print(f"Te olete {vanus} aastat vana!")

#
def kontrollitav_vanus(vanuse_kontroll):
    if 16 > vanuse_kontroll >= 14:
        return "Tattnina"
    if 18 > vanuse_kontroll >= 16:
        return "Noor"
    if 21 > vanuse_kontroll >= 18:
        return "Täisealine"
    if 24 > vanuse_kontroll >= 21:
        return "Joodik"
    if 40 > vanuse_kontroll >= 24:
        return "Sõitija"
    if vanuse_kontroll >= 40:
        return "President"
        
print("Olete", kontrollitav_vanus(vanus))


vanused = {
16: "Tattnina",
18: "Noor",
21: "Täisealine",
24: "Joodik",
30: "Sõitija",
40: "President"
}

print(vanused.get(vanus))