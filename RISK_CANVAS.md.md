Lienzo de Gestión de Riesgos para IA Clínica (Basado en NIST IA RMF \& ISO/IEC 23894)



**Función NIST:** Map

**Categoría de riesgo:** Sesgo (Bias)

**Descripción del riesgo:**  El LLM subyacente puede tener sesgos inherentes que se manifiesten en la interpretación de las tareas o en la generación de resúmenes, incluso con datos sintéticos

**Estrategia de mitigación:** Diseñar prompts que instruyan explícitamente al modelo a ser objetivo y basarse únicamente en los datos recuperados. Medición: En la Semana 8, realizar un análisis manual de 20 respuestas del agente para buscar lenguaje sesgado o interpretaciones no neutrales.



**Función NIST:** Map

**Categoría de riesgo:** Privacidad (Privacy)

**Descripción del riesgo:** El agente podría recuperar más datos del paciente de los estrictamente necesarios para una tarea (violación del principio de minimización de datos).

**Estrategia de mitigación:** Ser muy explícita en cuanto a los datos que voy a pedir que se extraigan, es decir, no pedir todos los datos, sino sólo los que voy a utilizar.



**Función NIST:** Measure

**Categoría de riesgo:** Seguridad (Security)

**Descripción del riesgo:** Vulnerabilidad a la inyección de prompts, donde un usuario malicioso podría intentar que el agente ejecute acciones no deseadas o revele información.

**Estrategia de mitigación:** Plantearía escenarios posibles de mal uso y en esos haría incapie en las pruebas para dejar en claro al agente lo que NO debe hacer.

