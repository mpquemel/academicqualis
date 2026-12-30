# Academic Qualis — Manual de usuario

**Versión 1.0.0** · Autor: **Melhym Quemel** — <mpquemel@gmail.com> · [Página del proyecto](https://github.com/mpquemel/academicqualis)

## 1. Descripción

**Academic Qualis** (`academicqualis`) es un complemento de NVDA que consulta, con un solo atajo, el estrato **Qualis CAPES** de una revista científica a partir de su **ISSN** copiado al portapapeles.

Con un único atajo puedes:

- Escuchar el estrato más reciente de la revista y el periodo de evaluación (por ejemplo, `Qualis A4 (2021-2024), Arquivos Brasileiros de Oftalmologia`).
- Abrir un informe histórico con todos los periodos de evaluación presentes en la base de datos y todas las áreas de evaluación de la revista.
- Trabajar completamente **sin conexión**: la base de datos está integrada en el complemento; no se realiza ningún acceso a la red y no se envía nada a ningún sitio.

El complemento está dirigido a investigadores, estudiantes, editores y revisores que necesitan conocer el estrato Qualis mientras leen un artículo, redactan un trabajo o comparan revistas candidatas.

## 2. Requisitos

- **NVDA 2026.1 o posterior** (Python 3.13, 64 bits).
- **Windows 10 o posterior**.
- **No requiere conexión a internet** — la base de datos es local y de solo lectura.

## 3. Instalación

1. Descarga el paquete `academicqualis-1.0.0.nvda-addon`.
2. Abre el archivo directamente o ve a **Menú NVDA → Herramientas → Tienda de complementos → Instalar desde origen externo** y selecciona el archivo descargado.
3. Confirma el aviso de instalación y reinicia NVDA cuando se te solicite.
4. Pulsa **NVDA+Shift+Q** para consultar un ISSN.

Para eliminarlo más adelante: **Menú NVDA → Herramientas → Tienda de complementos → Complementos instalados → Academic Qualis → Eliminar**.

## 4. Comandos y atajos de teclado

| Atajo | Categoría | Acción |
|---|---|---|
| **NVDA+Shift+Q** | Academic Qualis | Consulta el ISSN del portapapeles. **Pulsación simple:** anuncia el estrato y el periodo más recientes. **Doble pulsación:** abre el informe histórico de Qualis Capes. **Tercera pulsación o más:** se ignora (sin ventana adicional). |

Puedes personalizar este gesto en cualquier momento en **Menú NVDA → Preferencias → Gestos de entrada → Academic Qualis**.

> **Consejo.** El script está marcado como "hablar bajo demanda": en el modo de voz *bajo demanda* de NVDA (voz a petición), pulsar **NVDA+Shift+Q** sigue verbalizando el resultado, ya que el comando es una petición explícita del usuario.

## 5. Cómo se lee el ISSN

1. Copia un texto que contenga un ISSN — no hace falta que sea solo el ISSN. Por ejemplo, puedes seleccionar la frase completa `Publicado en Revista X, ISSN 0004-2749, vol. 13` y pulsar **Ctrl+C**.
2. Pulsa **NVDA+Shift+Q**.
3. El complemento extrae del texto el primer ISSN **válido**: acepta los formatos `1234-5678` (con guion) y `12345678` (sin guion), sin distinguir entre mayúsculas y minúsculas en el dígito de control `X`.
4. El ISSN se valida mediante su **dígito de control** (ISO 3297). Los números que no son un ISSN real — un código postal, una fecha como `20260708`, un número de teléfono — se ignoran y la búsqueda continúa a lo largo del texto.
5. Solo después de la validación se busca la revista en la base de datos integrada.

> **Nota.** Si aparecen varios ISSN en el texto copiado, se utiliza el primero válido. Para consultar otro, copia solo ese ISSN o ajusta la selección.

## 6. Uso paso a paso

### 6.1 Pulsación simple — estrato rápido

1. Copia un ISSN, por ejemplo `0004-2749`.
2. Pulsa **NVDA+Shift+Q** una vez.
3. NVDA anuncia: `Qualis A4 (2021-2024), Arquivos Brasileiros de Oftalmologia (Impresso)`.

El anuncio incluye siempre el periodo de evaluación, de modo que una revista cuya última evaluación sea anterior al cuatrienio vigente no se confunda con una actual.

### 6.2 Doble pulsación — informe histórico completo

1. Con el mismo ISSN todavía en el portapapeles, pulsa **NVDA+Shift+Q** de nuevo (rápidamente).
2. NVDA abre el informe **Historial Qualis Capes** en modo exploración HTML, con:

- el **título de la revista**;
- el **ISSN**;
- las **áreas de evaluación** — cuando la revista tiene más de un área, se enumeran todas (hasta 50; por ejemplo, *Arquivos Brasileiros de Oftalmologia* aparece en 20 áreas);
- el **historial de evaluaciones**, una línea por cada periodo encontrado: `2010-2012: B1`, `2021-2024: A4`.

3. Navega por el informe con las teclas habituales del modo exploración de NVDA: **H** para encabezados, **K** para enlaces y las flechas para leer línea por línea. El informe dispone de un botón **Cerrar** y un botón **Copiar** (para copiar el texto al portapapeles).
4. Pulsa **Enter** en el botón Cerrar (o **Escape**) para volver.

### 6.3 Qué significan los periodos

La base de datos integrada cubre cuatro periodos de evaluación:

| Periodo | Cobertura |
|---|---|
| 2010-2012 | Parcial (solo aparece una parte de las revistas) |
| 2013-2016 | Parcial |
| 2017-2020 | Parcial |
| 2021-2024 | Evaluación completa (todas las revistas) |

Cuando la revista no cuenta con evaluación en el periodo más reciente, la pulsación simple muestra igualmente el último periodo encontrado, claramente fechado — por ejemplo `Qualis B4 (2010-2012), ...`.

> **Consejo.** Para comparar dos revistas, copia el primer ISSN, pulsa **NVDA+Shift+Q**, luego copia el segundo ISSN y vuelve a pulsar. Si la segunda pulsación es demasiado rápida tras la primera, el complemento la interpreta como una doble pulsación y abre el informe de la primera revista; copia el nuevo ISSN (Ctrl+C) entre ambas pulsaciones — eso reinicia la secuencia.

### 6.4 Lectura del resultado en otras situaciones

| Qué ocurre | Qué escuchas |
|---|---|
| El portapapeles no tiene texto o no se puede leer | `Portapapeles vacío o formato no válido.` |
| El texto no contiene ningún ISSN con dígito de control válido | `No se encontró ningún ISSN válido en el portapapeles.` |
| ISSN válido pero no presente en la base de datos | `ISSN 0000-0000 no encontrado en la base de datos de Qualis.` |
| Revista encontrada | `Qualis <estrato> (<periodo>), <título>` |
| No se puede leer el índice de la base de datos | `Error al leer la base de datos.` (detalles en el registro de NVDA) |

## 7. Consejos para usuarios ciegos y con baja visión

- El resultado se anuncia mediante la voz de NVDA, por lo que funciona con cualquier sintetizador y a cualquier velocidad de voz.
- El informe de la doble pulsación es una ventana HTML navegable nativa de NVDA: respeta tu configuración de NVDA (nivel de puntuación, modo exploración, lectura de enlaces).
- En el informe, el botón **Copiar** copia todo el texto para que puedas pegarlo en un correo electrónico, un informe o una hoja de cálculo.
- No se almacena nada: el complemento no guarda historial de tus consultas ni escribe ningún archivo.

## 8. Configuración

No hay panel de opciones: el complemento no tiene ajustes que configurar. El atajo puede cambiarse en **Menú NVDA → Preferencias → Gestos de entrada → Academic Qualis**.

## 9. Solución de problemas

- **"Portapapeles vacío o formato no válido"** — el portapapeles no contiene texto o hay otra aplicación bloqueándolo. Vuelve a copiar el ISSN y repite la consulta.
- **"No se encontró ningún ISSN válido en el portapapeles"** — comprueba que el texto copiado incluya un ISSN; el dígito de control debe ser correcto (el último dígito, que puede ser `X`). Ejemplo de ISSN válido: `0004-2749`.
- **"ISSN ... no encontrado en la base de datos de Qualis"** — la revista no está evaluada en Qualis (o su ISSN ha cambiado). Verifica el ISSN publicado por la revista o en la página de CAPES/Plataforma Sucupira.
- **"Error al leer la base de datos"** — el archivo de datos del complemento está dañado; reinstala el complemento. Los detalles aparecen en el registro de NVDA (**Menú NVDA → Herramientas → Ver el registro**).
- **El complemento no dice nada** — confirma el gesto en **Gestos de entrada** y comprueba que el complemento esté activado en **Tienda de complementos → Complementos instalados**.

## 10. Historial de versiones

### 1.0.0

- Versión inicial.
- Consulta de Qualis Capes por ISSN, con validación del dígito de control ISO 3297.
- Pulsación simple para el estrato más reciente (con periodo de evaluación) y doble pulsación para el informe histórico completo.
- Base de datos Qualis 2010-2024 integrada (2021-2024 completa), con la lista de áreas de evaluación de cada revista.
- Interfaz y manual traducidos a 17 idiomas.

## 11. Privacidad

El complemento funciona completamente sin conexión: solo lee el texto del portapapeles que has copiado y la base de datos local incluida en el paquete. No se conecta a internet, no envía datos y no escribe archivos.

## 12. Licencia

GPL v2 — la misma licencia que NVDA.

## 13. Créditos

- Autor: Melhym Quemel — <mpquemel@gmail.com>
- Datos: CAPES / Plataforma Sucupira.
