<p align="right"><strong>Español</strong> · <a href="README.en.md" lang="en">English</a></p>

<h1 align="center"><img src="frontend/publico/favicon.svg" width="36" alt=""> DidaxIA</h1>
<p align="center"><strong>Tutor de cálculo diferencial en español</strong></p>
<p align="center">
  <a href="https://didaxia.pro/">Plataforma</a> ·
  <a href="https://app.didaxia.pro/">Ingresar</a> ·
  <a href="https://didaxia.pro/investigacion">Estudio</a> ·
  <a href="docs/instalacion.md">Instalación</a>
</p>

**«¿De dónde sale ese 2x?»** Para responder, hace falta saber qué función se está derivando y qué paso acaba de intentar el estudiante. DidaxIA es un tutor de inteligencia artificial que conserva el ejercicio entre mensajes. Así, al trabajar con límites y derivadas, el estudiante puede mostrar su procedimiento, pedir una pista y retomar el cálculo donde surgió la duda.

<p align="center">
  <a href="OE3/var-conversacion-computador-claro-electrico.png"><img src="OE3/var-conversacion-computador-claro-electrico.png" width="65%" alt="En el computador, el tutor muestra la derivada de un polinomio y señala la operación que comprobó."></a>
  <a href="OE3/Cal-2.png"><img src="OE3/Cal-2.png" width="29%" alt="En el celular, la graficadora compara la parábola y = x² con su derivada y = 2x."></a>
</p>

En el computador, la pantalla reúne la conversación y las expresiones del ejercicio. En el celular se puede escribir con el teclado matemático y comparar una función con su derivada.

<details>
<summary><strong>Ver cómo se pasa de la pista a la gráfica · 18 s</strong></summary>

Desde la conversación, el estudiante abre la gráfica de la función, cambia la escala y consulta la tabla de valores.

[![Demostración de la sustentación. El estudiante amplía la curva y consulta las coordenadas de varios puntos.](docs/videos/tutor-grafica.webp)](docs/videos/tutor-grafica.mp4?raw=1)

[Descargar el video de la graficadora](docs/videos/tutor-grafica.mp4?raw=1) · MP4 sin audio · 2,09 MB

</details>

<details>
<summary><strong>Ver cómo se consulta la actividad del grupo · 9 s</strong></summary>

El equipo de investigación revisa la actividad semanal y abre la opción para descargar la ficha del indicador «Retorno a 7 días».

[![Demostración de la sustentación. El panel muestra los indicadores de uso del tutor y permite elegir una ficha para descargarla en PDF.](docs/videos/indicadores.webp)](docs/videos/indicadores.mp4?raw=1)

[Descargar el video del panel de investigación](docs/videos/indicadores.mp4?raw=1) · MP4 sin audio · 1,03 MB

</details>

La [portada pública](https://didaxia.pro/) permite recorrer las pantallas sin iniciar sesión. Para conversar con el tutor se necesita una cuenta institucional autorizada.

## Cómo se revisa un paso

El equipo preparó una [prueba de diez turnos](https://github.com/YeisonMunoz69/didaxia-research-artifacts/blob/v0.2.0/technical/README.md) para observar cómo respondía el tutor a un intento incompleto. En el ejercicio se aplicaron logaritmos antes de derivar. Al llegar al término **−½ ln(x² + 1)**, la propuesta del séptimo turno fue **−½ · 1/(x² + 1)**. Faltaba derivar la expresión que está dentro del logaritmo natural (ln).

En el turno siguiente se aplicó la regla de la cadena. Al multiplicar por **2x**, la derivada de x² + 1, se obtuvo **−x/(x² + 1)**. El tutor dio por válido ese paso y mantuvo el ejercicio abierto porque aún faltaba reunir los demás términos y despejar la derivada. La tarea se cerró en el décimo turno, al comprobar el resultado completo.

El [registro de la prueba](https://github.com/YeisonMunoz69/didaxia-research-artifacts/blob/v0.2.0/technical/scripted-calculus-case.csv) conserva los mensajes preparados por el equipo y las decisiones del sistema. Permite examinar cómo se distinguió un avance parcial de la solución final. Las conversaciones de los estudiantes del piloto permanecen bajo acceso restringido.

## Del diseño al aula

DidaxIA surgió como trabajo de grado en la Institución Universitaria Colegio Mayor del Cauca (UNIMAYOR), en Colombia. Una de las preguntas de investigación fue qué indicios de dificultad se pueden reconocer en el diálogo. Si alguien repite un paso después de una corrección, por ejemplo, conviene revisar qué explicación recibió antes de atribuir el error a una idea equivocada.

En julio de 2026, una primera revisión de 117 informes orientó el diseño. En agosto, dos docentes de cálculo ayudaron a precisar cómo ofrecer pistas y qué información mostrar sobre el trabajo del grupo. El equipo definió 30 requisitos funcionales y en octubre contrastó las decisiones de diseño con una selección de 162 informes de la revisión sistemática.

### Qué se observó en el piloto

Durante cuatro semanas, del **16 de septiembre al 9 de octubre de 2026**, se estudió cómo se usaba el tutor en cursos universitarios. La participación fue voluntaria. El análisis reunió **251 conversaciones de 113 personas**, con 1.473 intercambios completos. Cada intercambio incluye un mensaje del estudiante y la respuesta registrada del tutor.

De los 83 formularios de cierre, 82 incluyeron una calificación numérica de satisfacción general. En **62 de esas 82 respuestas (75,61 %)** se eligió 4 o 5 en una escala de 1 a 5.

En una revisión posterior, ambas docentes dieron la puntuación máxima a los cuatro criterios de uso del panel y coincidieron en valorar favorablemente 13 de los 26 criterios de contenido. Sus observaciones señalaron, entre otros aspectos, la necesidad de precisar para qué valores de la variable es válida una expresión.

El capítulo 5 de la monografía documenta un límite de la lectura automática del diálogo. El sistema identificó dos expresiones de tensión en 758 intervenciones evaluables. Ese recuento describe lo que quedó por escrito, pero no permite saber cuántos estudiantes sintieron tensión.

El piloto permitió conocer cómo se usó DidaxIA y qué opinó el grupo. Para saber si el tutor ayudó a aprender cálculo haría falta una evaluación del desempeño que permitiera comparar resultados. El estudio se realizó en una sola institución y no incluyó esa comparación.

[Datos agregados y verificador de cifras](https://github.com/YeisonMunoz69/didaxia-research-artifacts/tree/v0.2.0) · [Cómo se calcularon los resultados](https://github.com/YeisonMunoz69/didaxia-research-artifacts/blob/v0.2.0/analysis-guide.md) · [Preguntas de las encuestas](https://github.com/YeisonMunoz69/didaxia-research-artifacts/tree/v0.2.0/instruments)

## Recorrido por la plataforma

Cada rol permite responder una pregunta distinta sobre el mismo ejercicio. Las capturas se pueden abrir a tamaño completo. Las cifras de las pantallas son ejemplos de uso de la interfaz. Los resultados del piloto se pueden consultar en las tablas del estudio.

<details>
<summary><strong>Estudiante · ¿Cómo puedo explorar una función?</strong></summary>

Al escribir una expresión se puede consultar la curva y revisar valores concretos en una tabla. Por ejemplo, al comparar una parábola con su derivada, conviene observar qué ocurre con la pendiente cerca del vértice y contrastar esa lectura con los valores a ambos lados.

<p align="center">
  <a href="OE3/var-grafica-computador-claro-electrico.png"><img src="OE3/var-grafica-computador-claro-electrico.png" width="74%" alt="La graficadora muestra la expresión junto a la parábola en el plano cartesiano."></a>
  <a href="OE3/Cal-1.png"><img src="OE3/Cal-1.png" width="24%" alt="Tabla de valores de la función en un celular."></a>
</p>

El estudiante también puede abrir un pasaje citado por el tutor y volver al ejercicio. La biblioteca permite localizar el capítulo de origen para revisar la explicación en contexto.

[Teclado matemático](imagenes/teclado-celular.webp) · [Biblioteca](OE3/var-biblioteca-computador-claro-electrico.png) · [Taller guiado](OE3/var-diapositivas-computador-claro-electrico.png) · [Preferencias de lectura](OE3/colores-1.png)

</details>

<details>
<summary><strong>Docente · ¿Qué conviene retomar en clase?</strong></summary>

El panel reúne la actividad del grupo durante el periodo elegido. Permite revisar qué conceptos se trabajaron y con qué frecuencia se consultaron materiales. Para entender una dificultad concreta, el docente puede revisar los casos enviados a supervisión.

<p align="center"><a href="imagenes/docente-computador.webp"><img src="imagenes/docente-computador.webp" width="82%" alt="Panel de un grupo de demostración con selección de fechas y datos de participación."></a></p>

Si el docente corrige una respuesta, el estudiante recibe la aclaración en un mensaje posterior. La [vista de supervisión](frontend/src/docente/rutas/ColaDeSupervision.svelte) conserva la explicación original para que se pueda identificar qué cambió.

</details>

<details>
<summary><strong>Investigación · ¿Qué material acompañó la respuesta?</strong></summary>

El panel permite distinguir entre las ocasiones en que el sistema recuperó un fragmento de la biblioteca y aquellas en que se abrió una fuente. Encontrar un pasaje y consultarlo son acciones distintas. Ninguna de las dos indica por sí sola que se haya comprendido el contenido.

<p align="center"><a href="OE3/var-investigadorcomputador-claro-electrico.png"><img src="OE3/var-investigadorcomputador-claro-electrico.png" width="92%" alt="Panel con indicadores separados de recuperación de fragmentos y apertura de fuentes."></a></p>

El equipo también puede preparar [encuestas y presentaciones](imagenes/recursos-celular.webp) para los cursos. El acceso a registros individuales depende del rol y de las autorizaciones aplicables.

</details>

## Cómo funciona el tutor

La interfaz, desarrollada con Svelte, envía la consulta al servidor en Python mediante FastAPI. El servidor identifica el ejercicio en curso y coordina la búsqueda de material del curso, la selección de una pista y la comprobación matemática. La ruta depende de lo que el estudiante pregunte y de la información disponible.

<picture>
  <source media="(max-width: 650px)" srcset="docs/figuras/turno.es.movil.svg">
  <img src="docs/figuras/turno.es.svg" width="100%" alt="El tutor identifica el ejercicio y el paso propuesto, busca material si hace falta y elige cómo orientar al estudiante. Comprueba las operaciones que admite y registra si el ejercicio sigue abierto.">
</picture>

La flecha discontinua indica que el tutor puede retomar un ejercicio pendiente. Así, cuando el estudiante pregunta «¿de dónde sale ese 2x?», el tutor puede relacionar la duda con el paso anterior.

Cuando se necesita una fuente, el buscador consulta fragmentos del curso en PostgreSQL mediante pgvector, una extensión que permite encontrar textos relacionados con la pregunta. SymPy, el motor de cálculo simbólico, comprueba las operaciones que admite. El sello **«Verificado simbólicamente»** se refiere a la expresión señalada. La explicación que redacta el modelo de lenguaje puede contener errores incluso si el cálculo es correcto.

Antes de integrar la calculadora en DidaxIA, probamos el cálculo simbólico con SymPy en un [primer prototipo funcional](https://github.com/YeisonMunoz69/Prototipo-Inicial-Calculadora-Didaxia/blob/main/README.es.md). Allí se puede reproducir la derivada de **−½ ln(x² + 1)** del ejemplo anterior y comparar la función con su derivada en la gráfica.

El [orden de las operaciones](adaptadores/entrantes/http/composicion.py) permite seguir una consulta desde el servidor hasta el registro de la respuesta. Para revisar decisiones concretas, se puede consultar cómo se [conserva el ejercicio](dominio/filtros/continuidad.py), [evalúa un intento](dominio/filtros/intento.py), [elige una estrategia de ayuda](dominio/filtros/estrategia.py) y [comprueba la respuesta](dominio/filtros/verificacion.py).

<details>
<summary><strong>Qué se probó durante el desarrollo</strong></summary>

En la ejecución de integración 88 se aprobaron 8.127 pruebas automatizadas, 6.869 del servidor y 1.258 de la interfaz. Entre otros aspectos, se revisaron la continuidad del ejercicio, los permisos y la respuesta ante fallos. El capítulo 6 de la monografía documenta esa ejecución. La entrega pública contiene el código de la aplicación y permite [comprobar una conversación](docs/instalacion.md#5-comprobar-una-conversación), pero no incluye la batería completa de pruebas del desarrollo.

</details>

## Instalación de la entrega universitaria

El [código de la entrega](https://github.com/YeisonMunoz69/DidaxIA-Universidad/tree/entrega-universitaria) incluye la aplicación y los materiales que se usan para buscar pasajes. Desde la raíz del repositorio, en Bash, se puede comprobar la integridad de los archivos antes de instalar.

```bash
cat VERSION-ENTREGA.txt
sha256sum -c MANIFIESTO-CORPUS.sha256
docker compose version
```

La [guía de instalación](docs/instalacion.md) explica cómo configurar Docker en un equipo o servidor, cargar los materiales y comprobar una conversación de prueba. Incluso en un equipo local, el inicio de sesión institucional y la generación de respuestas requieren servicios externos. Para revisar las cifras del piloto basta con [el paquete de evidencia](https://github.com/YeisonMunoz69/didaxia-research-artifacts/tree/v0.2.0) y Python 3.10 o posterior.

<details>
<summary><strong>Cómo comprobar los resultados publicados sin instalar el tutor</strong></summary>

En una carpeta distinta a la de la aplicación, se puede descargar la versión 0.2.0 del estudio y ejecutar el verificador. El programa revisa las sumas y distribuciones de las tablas agregadas y la secuencia del ejemplo de diez turnos. No accede al servicio ni a registros individuales.

```bash
git clone --branch v0.2.0 --depth 1 https://github.com/YeisonMunoz69/didaxia-research-artifacts.git
cd didaxia-research-artifacts
python verify.py
```

</details>

## Equipo

**[Fabián Armando Hoyos Cerón](https://github.com/fdk06)** y **[Yeison Javier Muñoz Gómez](https://github.com/YeisonMunoz69)** desarrollaron DidaxIA como trabajo de grado en Ingeniería Informática de UNIMAYOR, bajo la dirección de **Juan José Caiza Narváez**. Yeison lideró la investigación y el desarrollo de DidaxIA, desde la revisión de literatura hasta la puesta en marcha del tutor y el piloto en el aula.

[Repositorio público](https://github.com/YeisonMunoz69/DidaxIA-Universidad) · [Versión de la entrega](VERSION-ENTREGA.txt) · [Permisos por obra](contenido/corpus/fuentes.json)
