#E2
#EAAP
import pyfiglet
from rich.console import Console
console = Console()
titulo = pyfiglet.figlet_format("EAAP")
console.print(titulo, style="bold cyan")

lista=[]#creamos la lista vacia para almacenar los numeros ingresados por el usuario
numero=int(console.input("[bold blue]📝Ingrese un numero en la lista: [/bold blue]"))#solicitamos al usuario que ingrese un numero entero
while numero>=0:
    lista.append(numero)
    numero=int(console.input("[bold blue]📝Ingrese otro numero en la lista (ingrese un numero negativo para terminar): [/bold blue]"))
for numero in lista:
    console.print("[bold green]%d[/bold green] " % numero, end="")#imprimimos cada numero ingresado por el usuario en la misma linea