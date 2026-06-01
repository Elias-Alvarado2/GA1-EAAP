#E2
#EAAP
import pyfiglet
from rich.console import Console
console = Console()
titulo = pyfiglet.figlet_format("EAAP")
console.print(titulo, style="bold cyan")

notas=[]
for i in range(1,11):
    while True:
        nota=int(console.input("[bold blue] 📝Ingrese la nota %d: [/bold blue]" % i))#solicitamos al usuario que ingrese 10 notas y las almacenamos en la lista
        if nota>=0 and nota<=100:#validamos que la nota ingresada sea un numero entre 0 y 100
            notas.append(nota)
            break
        else:
            console.print(" [bold red]❌La nota debe ser un numero entre 0 y 100. Intente nuevamente. [/bold red]")
print("Notas ingresadas:", end="")
for nota in notas:
    console.print("[bold blue]%d[/bold blue] " % nota, end="")#imprimimos las notas ingresadas por el usuario
print()
console.print(" [bold green]Nota media: %f[/bold green]" % (sum(notas)/len(notas)))#calculamos e imprimimos la nota media
console.print(" [bold yellow]Nota mas alta: %d[/bold yellow]" % max(notas))#calculamos e imprimimos la nota mas alta
console.print(" [bold red]Nota mas baja: %d[/bold red]" % min(notas))#calculamos e imprimimos la nota