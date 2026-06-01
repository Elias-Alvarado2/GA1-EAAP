#E7
#EAAP
import pyfiglet
from rich.console import Console
console = Console()
titulo = pyfiglet.figlet_format("EAAP")
console.print(titulo, style="bold cyan")

lista1=[]#creamos las listas vacias 
lista2=[]  
lista3=[]

for i in range (1,6):
    lista1.append(console.input("[bold blue]📝Ingrese la cadena %d: [/bold blue]" % i))#solicitamos al usuario que ingrese dato
for i in  range (1,6):
    lista2.append(console.input("[bold blue]📝Ingrese la cadena %d: [/bold blue]" % i))#solicitamos al usuario que ingrese dato
    
for i in range(0,5):
    lista3.append(lista1[i]+lista2[i])#concatenamos cada elemento de las listas 1 y 2 y los almacenamos en la lista 3


console.print("[bold magenta]La suma de los vectores es: [/bold magenta]"  ) #imprimimos cada elemento de la lista 3 
for numero in lista3:
    console.print(f"[bold magenta]{numero}[/bold magenta] ", end="")