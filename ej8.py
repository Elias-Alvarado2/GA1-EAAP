#E8
#EAAP
import pyfiglet
from rich.console import Console
console = Console()
titulo = pyfiglet.figlet_format("EAAP")
console.print(titulo, style="bold cyan")

nombres=[]
edades=[]
while True:
    nombre = console.input("[bold blue]📝Ingrese el nombre de la persona : [/bold blue]")
    if nombre !="*":
        nombres.append(nombre)
        edad = int(console.input("[bold blue]📝Ingrese la edad de la persona: [/bold blue]"))
        edades.append(edad)
    if nombre=="*":
        break
edad_maxima=max(edades)
console.print("[bold magenta]Alumnos mayores de edad: [/bold magenta]"  )
for nombre, edad in zip(nombres, edades):
    if edad ==edad_maxima:
        console.print(f"[bold magenta]{nombre}[/bold magenta] ", end="")