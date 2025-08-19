from clase1.animal import Animal

mi_animal = Animal(
    nombre="carlos",
    peso=12.5,
    propietario="leider negrette",
    fecha_cumpleanos="2020-04-15",
    fecha_ultima_vacuna="2025-07-01"
)
print("Nombre:", mi_animal.get_nombre())
print("Peso:", mi_animal.get_peso())
print("Propietario:", mi_animal.get_propietario())
print("Fecha de cumpleaños:", mi_animal.get_fecha_cumpleanos())
print("Fecha de última vacuna:", mi_animal.get_fecha_ultima_vacuna())
