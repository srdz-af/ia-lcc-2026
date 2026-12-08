# RAG y recuperación

La generación aumentada por recuperación combina un buscador con un modelo generativo. Primero el sistema recibe una pregunta y la transforma en un vector. Después compara ese vector con los vectores de fragmentos almacenados en una colección. Finalmente entrega los fragmentos mejor posicionados a un modelo que redacta una respuesta anclada.

La ventaja principal es que el sistema puede trabajar con documentos que no formaron parte del entrenamiento del modelo. También permite actualizar el conocimiento agregando documentos, sin volver a entrenar el modelo generativo. Las citas hacen posible revisar qué evidencia fue usada y detectar cuándo una afirmación no tiene apoyo.

Un pipeline RAG debe mantener separado el momento de recuperación y el momento de generación. Si el modelo recibe solamente la pregunta, puede contestar con memoria paramétrica y producir una afirmación no respaldada. Si recibe contexto numerado, la aplicación puede pedirle que cite cada afirmación y puede mostrar al usuario los fragmentos exactos.

La calidad depende de la segmentación. Un fragmento demasiado pequeño pierde el contexto; uno demasiado grande mezcla temas y aumenta el costo de generación. Por eso se suelen usar fragmentos de tamaño fijo con una zona de solapamiento entre vecinos. La recuperación debe ser evaluada con preguntas del dominio y preguntas que deliberadamente no aparecen en el corpus.

La abstención es parte del diseño. Cuando ningún resultado alcanza un umbral razonable, el sistema debe decir que no encuentra evidencia suficiente. Una respuesta vacía o una respuesta inventada es peor que reconocer la ausencia de información.

La recuperación puede mejorarse con metadatos, filtros por fuente y consultas reformuladas, pero esas mejoras no eliminan la necesidad de citas. En una revisión, la persona debe poder ir de la afirmación a un fragmento concreto. Por esa razón el identificador del chunk, el nombre del archivo y la posición se conservan durante todo el ciclo. Una aplicación responsable mide por separado recuperación, fidelidad y relevancia; una respuesta fluida no demuestra que el fragmento correcto haya sido recuperado.

En términos operativos, la pregunta pasa por una etapa de representación, una etapa de búsqueda y una etapa de composición. La búsqueda no debe ocurrir después de la generación: para entonces el modelo ya habría decidido qué decir. El prompt de generación debe recibir un contexto limitado para reducir ruido y costo. Si dos fragmentos repiten la misma idea, se pueden eliminar duplicados antes de llamar al modelo. Si una fuente contradice a otra, la respuesta debe señalar la contradicción o abstenerse, nunca ocultarla.
