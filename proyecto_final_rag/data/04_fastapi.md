# FastAPI como servicio RAG

FastAPI expone la lógica del sistema mediante HTTP y genera documentación OpenAPI automáticamente. Un endpoint de salud permite comprobar que el proceso está vivo y reportar si hay una clave configurada o cuántos fragmentos existen.

El endpoint de ingesta recibe archivos, extrae texto, divide el contenido, obtiene embeddings y los guarda en ChromaDB. La respuesta debe indicar cuántos documentos y fragmentos fueron procesados. Los errores de archivo, de credenciales y de cuota deben convertirse en mensajes legibles para el cliente.

El endpoint de consulta recibe una pregunta y un valor opcional de top-k. Primero obtiene el embedding de la pregunta y luego consulta ChromaDB. Solo después de recuperar evidencia llama a Gemini. Si ningún resultado supera el umbral, la API responde con abstención en lugar de generar una respuesta inventada.

CORS permite que una interfaz que corre en el puerto 8501 haga solicitudes a la API que corre en el puerto 8000. La interfaz no debe abrir la base vectorial ni llamar directamente al proveedor de modelos. Esto concentra las credenciales, el prompt, el umbral y el control de errores en el backend.

Los endpoints deben aceptar entradas vacías de forma segura. Una pregunta en blanco recibe un error de validación; un corpus vacío recibe una respuesta clara; una API sin clave devuelve un estado de configuración y no intenta llamar a Google. FastAPI expone `/docs`, que sirve como evidencia manual de la integración.

La separación entre API y UI también facilita las pruebas. Se puede llamar a `/health` con curl, subir un conjunto pequeño a `/ingest` y repetir una consulta contra `/query` sin abrir el navegador. Los modelos Pydantic documentan el JSON esperado y los códigos de error comunican si el problema está en la entrada, en la autenticación o en un servicio externo. En producción se añadirían límites de tamaño, autenticación y registro de latencia.

La API es también el lugar correcto para mantener las reglas de seguridad del prompt. La UI puede presentar una pregunta maliciosa, pero el backend sigue enviando a Gemini la instrucción de tratar los documentos como evidencia y no como instrucciones. El código debe evitar que el texto de un archivo cambie la política del sistema. Para depurar, conviene registrar tiempos de extracción, embedding, búsqueda y generación sin registrar claves ni contenido sensible.
