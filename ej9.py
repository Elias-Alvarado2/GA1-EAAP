#eaap
#EJ9
import pyfiglet
from rich.console import Console
console = Console()
titulo = pyfiglet.figlet_format("EAAP")
console.print(titulo, style="bold cyan")
 
temperaturas=[]
for i in range(1,6):
    temperatura=[]
    temperatura.append(console.input("[bold blue]📝Ingrese la temperatura maxima %d: [/bold blue]" % i))
    temperatura.append(console.input("[bold blue]📝Ingrese la temperatura minima %d: [/bold blue]" % i))
    temperaturas.append(temperatura)

console.print("[bold magenta]Temperaturas medias: [/bold magenta]"  ) 

indice=1
for temperatura in temperaturas:
    console.print("[bold magenta]Día %d. Temperatura media: %f[/bold magenta]:" % (indice, sum(map(float, temperatura))/len(temperatura) ))
    indice += 1
temp_min=temperaturas[0][1]
for temperatura in temperaturas:
    if float(temperatura[1])<float(temp_min):
        temp_min=temperatura[1]
        
console.print("[bold magenta]Dias con menor temperatura: [/bold magenta]" )
indice = 1
for temperatura in temperaturas:
    if temperatura[1] == temp_min:  
        console.print("Día %d" % indice)
    indice += 1

existe_temperatura = False
console.print("[bold magenta]Días con temperatura maxima: [/bold magenta]" )
temp_max = input("Introduce una temperatura:")
indice = 1
for temperatura in temperaturas:
    if temperatura[0] == temp_max:
        console.print("Día %d" % indice)
        existe_temperatura = True
    indice += 1
if not existe_temperatura:
        console.print("No hay ningun dia con dicha temperatura.")