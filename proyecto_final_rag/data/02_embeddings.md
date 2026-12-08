# Embeddings y similitud semántica

Un embedding representa un texto como una lista de números. El objetivo no es asignar un número a cada palabra de forma aislada, sino ubicar textos semánticamente relacionados cerca unos de otros en un espacio vectorial. Así, una pregunta y un párrafo pueden coincidir aunque no usen exactamente la misma redacción.

Para indexar, cada fragmento se envía al modelo de embeddings y el vector resultante se guarda junto con el texto y sus metadatos. Al consultar, la pregunta se incrusta con el mismo modelo. Usar modelos diferentes para documentos y consultas rompe la geometría compartida y hace que la comparación deje de ser confiable.

La similitud del coseno compara la dirección de dos vectores. Una puntuación alta indica que la pregunta y el fragmento son cercanos. En una aplicación real conviene medir la distribución de puntuaciones del corpus antes de elegir un umbral de abstención. El umbral no debe confundirse con una probabilidad: es una señal de similitud, no una garantía de verdad.

Los embeddings no generan respuestas. Son una representación para recuperar candidatos. La generación ocurre después, cuando un modelo de lenguaje recibe la pregunta y los candidatos seleccionados. En este proyecto Google AI crea los embeddings de los documentos y de las preguntas, mientras que ChromaDB conserva los vectores y ejecuta la búsqueda.

Un modelo de embeddings puede recibir instrucciones distintas para documentos y consultas, como `RETRIEVAL_DOCUMENT` y `RETRIEVAL_QUERY`, pero ambas operaciones deben pertenecer al mismo espacio vectorial. También es importante controlar el tamaño máximo de cada entrada y enviar lotes pequeños cuando la cuota del proveedor sea limitada.

El tamaño del vector no es una medida directa de calidad. Un vector grande puede representar más señales, pero también aumenta almacenamiento y tiempo de consulta. La aplicación debe fijar el modelo en configuración para que una reconstrucción futura sea reproducible. Si se cambia el modelo, conviene reconstruir la colección completa en lugar de mezclar vectores incompatibles. Las pruebas deben incluir frases equivalentes, preguntas con palabras distintas y consultas ajenas al dominio.

La incrustación de un documento debe incluir suficiente texto para representar su tema, pero no tanto como para que el resultado abarque varios temas sin foco. El solapamiento entre chunks ayuda cuando una definición comienza al final de un fragmento y continúa al principio del siguiente. En colecciones extensas, la búsqueda se puede combinar con filtros de metadatos y una etapa de reranking. La decisión de producción debe medirse con un conjunto de consultas anotadas, no con una sola pregunta que produzca una respuesta convincente.
