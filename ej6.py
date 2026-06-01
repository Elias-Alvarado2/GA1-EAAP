#E2
#EAAP
import pyfiglet
from rich.console import Console
console = Console()
titulo = pyfiglet.figlet_format("EAAP")
console.print(titulo, style="bold cyan")


dias=[31,28,31,30,31,30,31,31,30,31,30,31]#creamos una lista con el numero de dias de cada mes del año
nombre_mes=["Enero","Febrero","Marzo","Abril","Mayo","Junio","Julio","Agosto","Septiembre","Octubre","Noviembre","Diciembre"]#creamos una lista con el nombre de cada mes del año
while True:
    mes=int(console.input("[bold blue]📝Ingrese el numero del mes (1-12): [/bold blue]"))#solicitamos al usuario que ingrese el numero del mes
    if 1 <= mes <= 12:
        break
    console.print("[bold red]❌ Por favor, ingrese un numero valido (1-12).[/bold red]")
console.print(f"[bold green]El mes de {nombre_mes[mes-1]} tiene {dias[mes-1]} dias.[/bold green]")#imprimimos el nombre del mes y el numero de dias que tiene utilizando las listas creadas anteriormente