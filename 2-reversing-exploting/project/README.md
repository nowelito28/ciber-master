# Ingeniería inversa y exploiting

Proyecto LaTeX de la práctica del Máster en Ciberseguridad: Defensiva y Ofensiva de la UCM, curso 2026–2027. Autor: Noel Rodríguez Pérez. Profesor: D. Pablo San Emeterio.

## Estado

Memoria preparada exclusivamente con las diez preguntas y sus requisitos de respuesta, sin soluciones. El PDF incluye portada e índice, seguidos de las diez preguntas; no incluye resumen, introducción ni bibliografía. La guía de trabajo se mantiene fuera de la memoria. Los archivos auxiliares de introducción y referencias se conservan sin incluirlos en `main.tex`, por si se necesitan más adelante.

Se mantienen la clase `book`, los recursos de portada UCM, tipografía, márgenes, interlineado, encabezados, reglas de capítulos y cajas de enunciado de `../../1-cripto/project`. Se conserva la organización en configuración, secciones, ejercicios, scripts y recursos. Las carpetas específicas de criptografía se sustituyen por espacios para los diez ejercicios; no se arrastran soluciones, salidas ni datos de la práctica anterior.

## Estructura

```text
project/
├── main.tex                 # Punto de entrada
├── main.pdf                 # Copia actualizada por make pdf
├── tarea.pdf                # Copia íntegra del enunciado
├── Makefile
├── .latexmkrc
├── .gitignore
├── config/                  # Datos, paquetes, estilo, comandos y esquemas
├── secciones/               # Preguntas y archivos auxiliares no incluidos
│   ├── ejercicios/          # Diez archivos independientes
│   └── anexos/              # Reservado; no incluido todavía
├── scripts/                 # pregunta-1 a pregunta-10, sin implementaciones
├── recursos/
│   ├── capturas/            # pregunta-1 a pregunta-10
│   ├── listados/            # pregunta-1 a pregunta-10
│   ├── salidas/             # pregunta-1 a pregunta-10
│   ├── esquemas/            # Reservado para diagramas
│   ├── figuras/
│   └── vectoriales/         # Identidad UCM y procedencia
└── build/                   # PDF y auxiliares de compilación
```

## Correspondencia de ejercicios

Las carpetas `pregunta-N` conservan el criterio del proyecto anterior. Los identificadores R/E respetan la numeración independiente de los bloques del enunciado.

| ID | Ejercicio | Carpeta de scripts y evidencias | Archivo en secciones/ejercicios |
| --- | --- | --- | --- |
| R1 | Crackme1 | `pregunta-1` | `01-crackme1.tex` |
| R2 | Crackme2 | `pregunta-2` | `02-crackme2.tex` |
| R3 | Crackme en .NET | `pregunta-3` | `03-crackme-dotnet.tex` |
| R4 | Ransomware en Atenea | `pregunta-4` | `04-ransomware-atenea.tex` |
| R5 | Malware real en .NET | `pregunta-5` | `05-malware-dotnet.tex` |
| E1 | Windows XP con Metasploit | `pregunta-6` | `06-xp-metasploit.tex` |
| E2 | Windows 2008: Nmap y Metasploit | `pregunta-7` | `07-w2008-nmap-metasploit.tex` |
| E3 | Masscan y Nmap | `pregunta-8` | `08-masscan-nmap.tex` |
| E4 | Exploit de test1 | `pregunta-9` | `09-exploit-test1.tex` |
| E5 | Exploit de test2 | `pregunta-10` | `10-exploit-test2.tex` |

## Compilar y editar

Desde este directorio, con TeX Live o MiKTeX, pdfLaTeX y latexmk instalados:

```sh
make pdf
```

Se genera `build/main.pdf` y se actualiza `main.pdf`. `make clean` elimina los auxiliares y conserva los PDF. Alternativa sin latexmk:

```sh
mkdir -p build
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build main.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build main.tex
cp build/main.pdf main.pdf
```

Para Overleaf, subir fuentes y recursos, elegir `main.tex` como documento principal y pdfLaTeX como compilador. No requiere shell escape.

Editar los datos comunes en `config/datos.tex` y cada ejercicio en su archivo independiente. Escribir la respuesta bajo el enunciado correspondiente. El comando `\captura{ruta}{descripción}{etiqueta}` permite insertar evidencias. Añadir referencias a las herramientas y fuentes realmente empleadas según avance el trabajo.

## Condiciones de la tarea

- Reversing: 5,5 puntos; exploiting: 4,5 puntos.
- R1–R3: contraseña, captura de la función en el desensamblador y explicación de su lógica.
- R4: todas las tareas de «Básica: ransomware» en Atenea. Sus nombres y cantidad quedan pendientes de consultar en la plataforma.
- R5: clave, explicación de su obtención y validación del descifrado.
- E1–E5: pasos y capturas, como máximo tres páginas por ejercicio. Revisar la extensión al completar el PDF; LaTeX no recorta el contenido automáticamente.
- Entrega: `TAREA_DNI_NOMBRE_APELLIDO1_APELLIDO2.zip`. No se prepara aún un ZIP de entrega porque la memoria está sin resolver.

## Material revisado y correspondencia temática

Los dos manuales completos y una segunda copia del enunciado están en `../../../Temario/Ingenieria-inversa_exploiting/`. El proyecto conserva el enunciado de la carpeta de esta práctica como `tarea.pdf`.

| Manual | Contenidos revisados | Relación con la memoria |
| --- | --- | --- |
| Malware y códigos maliciosos, v1.0.0, 90 páginas | Tipologías; análisis estático básico; PE, empaquetado y YARA; laboratorio y observación dinámica; desensamblado y .NET; API de Windows; depuración, sandboxing y memoria; inyección, persistencia, hooking y evasión; inteligencia de amenazas e IOCs. | Marco general y bloque R1–R5. |
| Vulnerabilidades, exploits y payloads, v1.0.0, 105 páginas | Laboratorio; clasificación e impacto; exploits y payloads; detección y herramientas; x86, memoria y convenciones de llamada; desbordamientos de pila y ejemplos docentes; protecciones y bastionado; cuestionario de repaso. | Base común para reversing y bloque E1–E5. |

Las referencias de página de la memoria usan las páginas reales de los PDF, pues los índices del temario tienen desfases. Los ejercicios adicionales y los cuestionarios del manual no se convierten en nuevos ejercicios evaluables.

### Diferencias documentales que conviene conservar

- El enunciado especifica Windows 10 para malware; el manual de malware menciona Windows 7. La plantilla recoge el entorno solicitado por el enunciado y deja pendiente documentar el utilizado realmente.
- Para E5, el enunciado pide «Shell_bind de meterpreter», mientras que el ejemplo del manual (p. 88) usa una shell bind distinta. La memoria conserva la petición del enunciado; la denominación concreta queda por aclarar al realizar la práctica. No se ha elegido ni generado ningún payload.
- E3 se conserva como requisito del enunciado, sin comandos, objetivos concretos ni resultados de escaneo.
- Los archivos del laboratorio y los materiales comprimidos son recursos de los ejercicios. No se han ejecutado, desensamblado ni incorporado sus soluciones a la plantilla.
