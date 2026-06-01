# E1
# EAAP
import pyfiglet
from rich.console import Console

console = Console()
titulo = pyfiglet.figlet_format("EAAP")
console.print(titulo, style="bold cyan")

import random  # importamos la libreria random para generar numeros aleatorios

lista_numeros = []  # creamos la lista vacia para almacenar los numeros generados
for i in range(1, 11):
    lista_numeros.append(
        random.randint(1, 10)
    )  # generamos 10 numeros aleatorios entre 1 y 10 y los almacenamos en la lista
for numero in lista_numeros:
    console.print(
        "[bold green]%d[/bold green] [bold yellow]%d[/bold yellow] [bold red]%d[/bold red]"
        % (numero, numero**2, numero**3)
    )  # imprimimos cada numero junto con su cuadrado y su cubo
