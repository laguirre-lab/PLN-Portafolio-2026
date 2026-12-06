# Publicar en GitHub desde PowerShell

Crear un repositorio público vacío en GitHub. Desde esta carpeta:

```powershell
git init
git add README.md requirements.txt .gitignore recursos VALIDACION.md PUBLICAR.md
git commit -m "Organiza estructura y documentación"
```

Revisar cada módulo y realizar commits reales a medida que se termine. Por ejemplo:

```powershell
git add 01_Fundamentos_IA_y_PLN
git commit -m "Integra fundamentos y expresiones regulares"
```

Repetir con los demás módulos. Después:

```powershell
git branch -M main
git remote add origin URL_DE_TU_REPOSITORIO
git push -u origin main
```

Verificar en incógnito que los enlaces, las imágenes y las salidas sean visibles.
