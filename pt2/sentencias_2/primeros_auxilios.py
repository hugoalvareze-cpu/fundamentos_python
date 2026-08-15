print("=== En caso de Primeros Auxilios ===")
print("Responde con 'si' o 'no' según corresponda.\n")

responde = input("¿La persona responde a estímulos? (si/no): ").lower()
if responde == "si":
        print("Valorar necesidad de llevarlo al hospital más cercano.")
                  
else:
        print(" Abrir la vía aérea.")

        respira = input("¿Respira? (si/no): ").lower()
        
        if respira == "si":
                print(" Permitir posición de suficiente ventilación.")
                
        
        else:
                print(" Administrar 5 ventilaciones y llamar a la ambulancia.")
                
                dato = True
                while dato:

                        signos = input("¿Tiene signos de vida? (si/no): ").lower()
                        if signos == "si":
                                print(" Reevaluar a la espera de la ambulancia.")
                                
                        else:
                                print(" Administrar compresiones torácicas hasta que llegue la ambulancia.")
                                
                       
                        llega = input("¿Llega la ambulancia? (si/no): ").lower()


                        if llega == "si": dato = False
      
print("fin")