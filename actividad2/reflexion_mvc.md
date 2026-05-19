1. ¿Qué responsabilidad asume cada uno de los tres componentes del MVC en esta aplicación?

En la arquitectura MVC cada componente cumple una función específica dentro de la aplicación. El model se encarga de representar y gestionar los datos, incluyendo la estructura de los productos y las operaciones relacionadas con su almacenamiento y manipulación. El Controller actúa como intermediario entre el modelo y la vista, procesando las solicitudes del usuario, ejecutando la lógica necesaria y enviando la información correspondiente. Finalmente, la Vista (View) es responsable de la presentación visual, mostrando la información al usuario mediante plantillas HTML sin contener lógica de negocio compleja.

2. ¿Qué ventajas aporta el uso de Blueprints frente a registrar todas las rutas en app.py?

El uso de Blueprints permite organizar las rutas en módulos independientes, evitando concentrar toda la configuración en un solo archivo. Esto mejora la mantenibilidad del proyecto, facilita el trabajo colaborativo y permite dividir la aplicación por funcionalidades. Además, los Blueprints favorecen la reutilización de componentes y hacen que la aplicación sea más escalable, ya que nuevas secciones pueden agregarse sin modificar directamente el archivo principal app.py

3. ¿Dónde queda mezclado el acceso a datos con la lógica del modelo? ¿Por qué podría ser un problema?

El acceso a los datos permanece mezclado dentro del modelo cuando la información se almacena directamente en estructuras en memoria, como listas definidas en el código. Esto implica que la lógica de negocio depende directamente del mecanismo de almacenamiento. Este acoplamiento puede convertirse en un problema si se desea cambiar a una base de datos real, ya que obligaría a modificar múltiples partes del sistema. Además, dificulta la realización de pruebas unitarias y limita la escalabilidad de la aplicación