import os

print("\033[46mTexto con fondo cian\033[0m")

sopa = """
V I U W J O W K P P D A J M K
N N R Z G I D I X T U P N I Q
T O G E N A E L O O B T N A H
N I A M G E B X F O W Q V N R
I C H U Z E W Q O H Q U A M V
R I S Z F K T V U N B X J E G
P D B J L C C N J J E D Y D I
J N V H Q R Q A F T P G B I N
V O E M L V A R I A B L E O T
L C N I O T T N A S O C N Z E
W P K H P R G Z D S T M T H G
O H D X N O D E X G U P E W E
A O A S T R I N G V R J D V R
G L P V I U S H A F X X X M I
W J P D M N D I A G R A M A H
"""

palabras = "PRINT, INPUT, STRING, INTEGER, CONDICION, DIAGRAMA, PSEUDO, VARIABLE, BOOLEAN, FLOAT, ELSE"
palabras_encontradas = ""
words_found = 0

while True:
    os.system("clear")
    print(sopa)
    palabra = input("Ingresa la palabra (1 para salir)\n-> ").upper()

    match palabra:
        case "1":
            break
        case "PRINT":
            sopa = sopa.replace("P D B J", "\033[46mP\033[0m D B J")
            sopa = sopa.replace("R I S Z", "\033[46mR\033[0m I S Z")
            sopa = sopa.replace("I C H U", "\033[46mI\033[0m C H U")
            sopa = sopa.replace("N I A M", "\033[46mN\033[0m I A M")
            sopa = sopa.replace("T O G E ", "\033[46mT\033[0m O G E ")
            if "|PRINT|" not in palabras_encontradas:
                words_found += 1
                palabras_encontradas += "|PRINT|"
            else:
                print("Palabra ya encontrada!")
                input("Enter para continuar")

        case "INPUT":
            sopa = sopa.replace("T U P N I", "\033[46mT U P N I\033[0m")
            if "|INPUT|" not in palabras_encontradas:
                words_found += 1
                palabras_encontradas += "|INPUT|"
            else:
                print("Palabra ya encontrada!")
                input("Enter para continuar\n")
        
        case "STRING":
            sopa = sopa.replace("S T R I N G", "\033[46mS T R I N G\033[0m")
            if "|STRING|" not in palabras_encontradas:
                words_found += 1
                palabras_encontradas += "|STRING|"
            else:
                print("Palabra ya encontrada!")
                input("Enter para continuar\n")

        case "INTEGER":
            sopa = sopa.replace("E D Y D I", "E D Y D \033[46mI\033[0m")
            sopa = sopa.replace("P G B I N", "P G B I \033[46mN\033[0m")
            sopa = sopa.replace("B L E O T", "B L E O \033[46mT\033[0m")
            sopa = sopa.replace("O C N Z E", "O C N Z \033[46mE\033[0m")
            sopa = sopa.replace("T M T H G", "T M T H \033[46mG\033[0m")
            sopa = sopa.replace("U P E W E", "U P E W \033[46mE\033[0m")
            sopa = sopa.replace("R J D V R", "R J D V \033[46mR\033[0m")
            if "|INTEGER|" not in palabras_encontradas:
                words_found += 1
                palabras_encontradas += "|INTEGER|"
            else:
                print("Palabra ya encontrada!")
                input("Enter para continuar\n")

        case "CONDICION":
            sopa = sopa.replace("N R Z G I", "\033[46mN\033[0m R Z G I")
            sopa = sopa.replace("O G E N A", "\033[46mO\033[0m G E N A")
            sopa = sopa.replace("I A M G E", "\033[46mI\033[0m A M G E")
            sopa = sopa.replace("C H U Z E", "\033[46mC\033[0m H U Z E")
            sopa = sopa.replace("I S Z F K", "\033[46mI\033[0m S Z F K")
            sopa = sopa.replace("D B J L C", "\033[46mD\033[0m B J L C")
            sopa = sopa.replace("N V H Q R", "\033[46mN\033[0m V H Q R")
            sopa = sopa.replace("O E M L V", "\033[46mO\033[0m E M L V")
            sopa = sopa.replace("C N I O T", "\033[46mC\033[0m N I O T")
            if "|CONDICION|" not in palabras_encontradas:
                words_found += 1
                palabras_encontradas += "|CONDICION|"
            else:
                print("Palabra ya encontrada!")
                input("Enter para continuar\n")
            

        case "DIAGRAMA":
            sopa = sopa.replace("D I A G R A M A", "\033[46mD I A G R A M A\033[0m")
            if "|DIAGRAMA|" not in palabras_encontradas:
                words_found += 1
                palabras_encontradas += "|DIAGRAMA|"
            else:
                print("Palabra ya encontrada!")
                input("Enter para continuar\n")


        case _:
            print("Palabra inexistente")
            input("Enter para continuar")

os.system("clear")
print(f"Cantidad de palabras encontradas: {words_found}")
print(palabras)