from pathlib import Path
import nbformat
from nbclient import NotebookClient

raiz = Path(__file__).resolve().parent
pendientes = [
    "01_perceptron_y_mlp.ipynb",
    "02_cnn_sentimiento.ipynb"
]

notebooks = sorted(
    archivo
    for archivo in raiz.glob("0*/*.ipynb")
    if archivo.name in pendientes
)

correctos = []
errores = []

for archivo in notebooks:
    print(f"\nEjecutando: {archivo.name}")

    try:
        nb = nbformat.read(archivo, as_version=4)

        cliente = NotebookClient(
            nb,
            timeout=600,
            kernel_name="plntf",    
            resources={
                "metadata": {"path": str(archivo.parent)}
            }
        )

        cliente.execute()
        nbformat.write(nb, archivo)

        correctos.append(archivo.name)
        print("CORRECTO")

    except Exception as e:
        errores.append(archivo.name)
        print(f"ERROR: {e}")

print("\n======= RESULTADOS =======")
print(f"Total: {len(notebooks)}")
print(f"Correctos: {len(correctos)}")
print(f"Con errores: {len(errores)}")

print("\nNotebooks con errores:")
for archivo in errores:
    print(archivo)