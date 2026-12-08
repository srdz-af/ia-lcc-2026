# ChromaDB e índices persistentes

ChromaDB es una base de datos orientada a colecciones de documentos y vectores. Una colección puede almacenar identificadores, textos, metadatos y embeddings. Cuando se consulta con un vector, Chroma devuelve los vecinos más cercanos y sus distancias.

La persistencia es importante para una aplicación local. Si el índice vive únicamente en memoria, reiniciar FastAPI obliga a volver a procesar todos los documentos. Con un cliente persistente y una ruta en disco, los datos sobreviven al reinicio del proceso. La carpeta `chroma/` se excluye del control de versiones porque es un artefacto generado.

Cada fragmento debe conservar al menos el nombre de su archivo y su posición. Esta información permite presentar una cita útil al usuario y diagnosticar errores de recuperación. También ayuda a reindexar o eliminar documentos en futuras versiones. Los identificadores estables evitan duplicar el mismo chunk cuando se vuelve a cargar un archivo.

Chroma no debe crear embeddings de forma silenciosa con otro modelo cuando el proyecto exige Google AI. La aplicación calcula explícitamente el vector con el modelo seleccionado y se lo pasa a las operaciones de alta y consulta. La distancia coseno se convierte en una puntuación aproximada para que la interfaz pueda mostrarla al usuario.

Un índice no sustituye la revisión del contenido. Un vecino cercano puede ser temáticamente parecido pero no responder la pregunta. Por eso la etapa de generación recibe varios candidatos, conserva sus fuentes y tiene permiso explícito para abstenerse.

La operación `upsert` permite repetir una ingesta sin crear copias cuando los identificadores son estables. En un sistema mayor conviene añadir una versión o un hash del archivo para detectar cambios. También se pueden implementar filtros por `source`, eliminación de documentos y colecciones separadas por curso. En todos los casos, la persistencia debe probarse cerrando y reiniciando el proceso, no solo verificando que la consulta funcione en una misma sesión.

Los metadatos forman parte de la trazabilidad. Un chunk puede guardar archivo, título, página, fecha y posición. Esa información no cambia la similitud, pero determina qué puede mostrar la UI y qué puede auditar una persona. La distancia que entrega el índice depende del espacio configurado; por eso el backend debe documentar cómo la convierte en score y no presentarla como una probabilidad. Un umbral calibrado en un corpus pequeño tendrá que revisarse cuando se agreguen nuevas fuentes.
