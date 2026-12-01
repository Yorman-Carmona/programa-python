# Fase 5 - Evaluación Final POA

**Universidad Nacional Abierta y a Distancia (UNAD)**
Curso: Fundamentos de Programación (213022) · Grupo: 213022A_2204
Estudiante: Yorman Stivens Carmona Santa

## Problema 3: Reabastecimiento de inventario

Programa en Python que, a partir de una matriz de inventario con el formato
`[Código, Nombre, Stock actual, Stock mínimo]`, calcula la cantidad exacta que se
debe pedir de cada artículo:

- Si el stock actual es menor que el mínimo: se pide `stock mínimo - stock actual`.
- Si el stock actual es mayor o igual al mínimo: se pide `0`.

## Funciones principales

| Función | Qué hace |
|---|---|
| `calcular_cantidad_a_pedir()` | Aplica la regla de negocio y devuelve la cantidad a pedir. |
| `mostrar_informe()` | Recorre la matriz y muestra la cantidad a pedir de cada artículo y los totales. |
| `agregar_articulo()` | Registra un artículo nuevo validando los datos. |
| `menu()` | Menú principal que se repite hasta que el usuario elige salir. |

## Cómo ejecutarlo

Requiere Python 3.

```bash
python reabastecimiento_inventario.py
```
