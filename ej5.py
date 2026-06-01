#E2
#EAAP
import pyfiglet
from rich.console import Console
console = Console()
titulo = pyfiglet.figlet_format("EAAP")
console.print(titulo, style="bold cyan")
import random  # importamos la libreria random para generar numeros aleatorios
lista=[]#creamos la lista vacia para almacenar los numeros 
for i in range(1,11):
    lista.append(random.randint(1,10))#generamos 10 numeros aleatorios entre 1 y 10 y los almacenamos en la lista
lista.sort()#ordenamos la lista de numeros de menor a mayor utilizando el metodo sort()
for numero in lista:
    console.print("[bold green]%d[/bold green] " % numero, end="")#imprimimos cada numero de la lista ordenada en la misma linea        
