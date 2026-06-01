#E2
#EAAP
import pyfiglet
from rich.console import Console
console = Console()
titulo = pyfiglet.figlet_format("EAAP")
console.print(titulo, style="bold cyan")

lista1=[]#creamos las listas vacias para almacenar las cadenas de texto ingresadas por el usuario y las cadenas en orden inverso
lista2=[]
for i in range(1,6):
    lista1.append(console.input("[bold blue]📝Ingrese la cadena %d: [/bold blue]" % i))#solicitamos al usuario que ingrese 10 cadenas de texto y las almacenamos en la lista
lista2=lista1[::-1]#creamos una nueva lista con las cadenas de texto en orden inverso
for cadena in lista2:
    console.print("[bold magenta]%s[/bold magenta]" % cadena)#imprimimos cada cadena de texto en orden inverso utilizando la libreria rich para darle formato al texto