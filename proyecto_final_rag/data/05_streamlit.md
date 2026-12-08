# Streamlit como interfaz

Streamlit permite construir una interfaz para cargar archivos y conversar con el sistema sin duplicar la lógica del backend. El usuario selecciona uno o varios documentos, la interfaz los envía como multipart a FastAPI y muestra el resultado de la indexación.

La pantalla de consulta debe mostrar la respuesta generada, las citas y los fragmentos recuperados. Mostrar el score y el origen ayuda a que el usuario pueda revisar la evidencia. Las citas `[1]`, `[2]` de la respuesta deben corresponder con el mismo orden visible en la interfaz.

La interfaz también debe representar estados que no son respuestas normales: API apagada, clave ausente, corpus vacío, documento sin texto y pregunta en blanco. Los errores visibles son preferibles a una pantalla que parece funcionar pero no tiene índice.

Un sistema RAG no reemplaza la revisión humana en preguntas delicadas. La interfaz debe comunicar que la respuesta depende del corpus cargado y que la abstención es una salida válida cuando no existe suficiente evidencia. La experiencia de usuario debe hacer visible la diferencia entre una respuesta respaldada y una respuesta que el sistema no puede contestar.

La UI no se conecta directamente con ChromaDB ni con Google AI. Solo hace solicitudes HTTP a FastAPI. Esta separación simplifica el despliegue, evita exponer la clave en el navegador y permite cambiar la interfaz sin alterar el pipeline de recuperación.

Un flujo de demostración útil muestra primero el estado de la API, después la carga de los cinco documentos y finalmente una pregunta con sus fuentes. La pregunta fuera del corpus es igualmente importante: permite observar que una respuesta honesta puede ser una abstención. Los scores deben presentarse como señales de similitud, no como porcentajes de certeza. La interfaz también debe conservar el historial de la sesión si se desea comparar varias preguntas, aunque ese reto es opcional para la primera entrega.

El diseño de la pantalla debe separar la respuesta de la evidencia. Una persona puede leer primero el resumen generado y abrir cada fuente para comprobarlo. Si no hay citas, la UI debe mostrar claramente que hubo abstención y no simular una respuesta parcial. Los errores de red deben conservarse visibles para que sea posible distinguir una API caída de una pregunta sin evidencia. En una entrega académica, estas señales hacen observable el camino completo del dato.
