# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA - Problema 5


def evaluar_jornada(horas_dias):
    total_horas = sum(horas_dias)
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
    return total_horas, clasificacion


def main():
    matriz_horas = [
        ["Carlos Méndez", 8, 9, 8, 9, 9],
        ["Laura Gómez", 8, 8, 8, 8, 8],
        ["Andrés Torres", 7, 8, 7, 8, 6],
        ["Sofía Martínez", 9, 9, 8, 9, 10],
    ]

    print("=" * 60)
    print(f"{'RECURSO':<20} | {'TOTAL HORAS':<13} | {'CLASIFICACIÓN'}")
    print("=" * 60)

    for recurso in matriz_horas:
        nombre = recurso[0]
        horas_semana = recurso[1:]
        total, estado = evaluar_jornada(horas_semana)
        print(f"{nombre:<20} | {total:<13} | {estado}")

    print("=" * 60)


if __name__ == "__main__":
    main()