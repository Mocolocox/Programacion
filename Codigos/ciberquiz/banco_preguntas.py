# banco_preguntas.py

BANCO_PREGUNTAS = {
    "Redes": {
        "facil": [
            {
                "pregunta": "¿Qué significa IP?",
                "opciones": ["Internet Process", "Internal Program", "Internet Protocol", "International Port"],
                "correcta": 2
            },
            {
                "pregunta": "¿Qué hace un router?",
                "opciones": ["Imprime documentos", "Dirige datos entre redes", "Reproduce musica", "Guarda archivos"],
                "correcta": 1
            },
            {
                "pregunta": "¿Qué es un protocolo de red?",
                "opciones": ["Un juego", "Un conjunto de reglas de comunicación", "Un hardware", "Un cable"],
                "correcta": 1
            },
            {
                "pregunta": "¿Qué es una topología de red?",
                "opciones": ["Forma de conexión de una red", "Un antivirus", "Un navegador", "Un archivo"],
                "correcta": 0
            },
            {
                "pregunta": "¿Qué es internet?",
                "opciones": ["Una red mundial de redes", "Un videojuego", "Un cable", "Un sistema operativo"],
                "correcta": 0
            }
        ],
        "medio": [
            {
                "pregunta": "¿Para qué sirve una dirección IP?",
                "opciones": ["Guardar archivos", "Identificar un dispositivo en una red", "Crear videojuegos", "Aumentar señal Wi-Fi"],
                "correcta": 1
            },
            {
                "pregunta": "¿Qué tipo de conexión suele ofrecer un router doméstico?",
                "opciones": ["Bluetooth", "Wi-Fi", "HDMI", "USB"],
                "correcta": 1
            },
            {
                "pregunta": "¿Qué protocolo se usa para navegar en sitios web?",
                "opciones": ["HTTP", "MP3", "JPG", "PNG"],
                "correcta": 0
            },
            {
                "pregunta": "¿En qué topología todos los equipos se conectan a un punto central?",
                "opciones": ["Anillo", "Bus", "Estrella", "Malla"],
                "correcta": 2
            },
            {
                "pregunta": "¿Qué significan las siglas WWW?",
                "opciones": ["World Wide Web", "Web World Work", "Wireless Web World", "World Web Wide"],
                "correcta": 0
            }
        ],
        "dificil": [
            {
                "pregunta": "¿Qué versión de IP utiliza direcciones de 128 bits?",
                "opciones": ["IPv4", "IPv5", "IPv6", "IPv3"],
                "correcta": 2
            },
            {
                "pregunta": "¿Qué dispositivo conecta normalmente el router para brindar acceso a internet?",
                "opciones": ["Un módem", "Un teclado", "Un monitor", "Una impresora"],
                "correcta": 0
            },
            {
                "pregunta": "¿Qué protocolo se utiliza para transferir archivos entre computadoras?",
                "opciones": ["FTP", "HTML", "RAM", "CPU"],
                "correcta": 0
            },
            {
                "pregunta": "¿Qué topología sigue funcionando aunque falle una conexión entre dos nodos gracias a múltiples rutas?",
                "opciones": ["Bus", "Malla", "Anillo", "Estrella"],
                "correcta": 1
            },
            {
                "pregunta": "¿Quién es considerado el creador de la World Wide Web?",
                "opciones": ["Bill Gates", "Steve Jobs", "Tim Berners-Lee", "Elon Musk"],
                "correcta": 2
            }
        ]
    },
    "Ciberseguridad": {
        "facil": [
            {
                "pregunta": "¿Qué es un malware?",
                "opciones": ["Programa malicioso", "Antivirus", "Hardware", "Router"],
                "correcta": 0
            },
            {
                "pregunta": "¿Qué busca el phishing?",
                "opciones": ["Mejorar internet", "Robar datos", "Actualizar Windows", "Aumentar FPS"],
                "correcta": 1
            },
            {
                "pregunta": "¿Cuál es una contraseña segura?",
                "opciones": ["123456", "password", "M@t!4s#89X", "abc123"],
                "correcta": 2
            },
            {
                "pregunta": "¿Qué hace un firewall?",
                "opciones": ["Bloquea accesos no autorizados", "Aumenta FPS", "Descarga juegos", "Limpia teclado"],
                "correcta": 0
            },
            {
                "pregunta": "¿Qué es un ataque DDoS?",
                "opciones": ["Antivirus", "Ataque que satura servidores", "Hardware", "Navegador"],
                "correcta": 1
            }
        ],
        "medio": [
            {
                "pregunta": "¿Qué tipo de malware puede replicarse automáticamente?",
                "opciones": ["Spyware", "Gusano", "Adware", "Rootkit"],
                "correcta": 1
            },
            {
                "pregunta": "¿Qué característica suele tener un correo phishing?",
                "opciones": ["Diseño profesional solamente", "Archivos de música", "Enlaces sospechosos y urgencia", "Buen rendimiento"],
                "correcta": 2
            },
            {
                "pregunta": "¿Qué método mejora la seguridad de una contraseña?",
                "opciones": ["Autenticación en dos pasos", "Compartirla con amigos", "Usar solo números", "Escribirla en papel"],
                "correcta": 0
            },
            {
                "pregunta": "¿Qué hace un firewall de red?",
                "opciones": ["Mejora gráficos", "Borra virus automáticamente", "Instala programas", "Filtra tráfico entrante y saliente"],
                "correcta": 3
            },
            {
                "pregunta": "¿Qué objetivo tiene un ataque de fuerza bruta?",
                "opciones": ["Mejorar internet", "Adivinar contraseñas", "Limpiar archivos", "Actualizar drivers"],
                "correcta": 1
            }
        ],
        "dificil": [
            {
                "pregunta": "¿Qué malware cifra archivos para pedir rescate?",
                "opciones": ["Spyware", "Troyano", "Keylogger", "Ransomware"],
                "correcta": 3
            },
            {
                "pregunta": "¿Qué técnica suplanta una web legítima para robar datos?",
                "opciones": ["Spoofing", "Minería", "Sniffing", "Debugging"],
                "correcta": 0
            },
            {
                "pregunta": "¿Cuál es la función principal de un hash en contraseñas?",
                "opciones": ["Mostrar la contraseña", "Compartir datos", "Almacenar contraseñas de forma segura", "Aumentar velocidad"],
                "correcta": 2
            },
            {
                "pregunta": "¿Qué protocolo se utiliza comúnmente en firewalls para filtrar tráfico web seguro?",
                "opciones": ["FTP", "HTTPS", "SMTP", "POP3"],
                "correcta": 1
            },
            {
                "pregunta": "¿Qué significa DDoS?",
                "opciones": ["Distributed Denial of Service", "Data Download System", "Digital Defense Service", "Direct Domain Server"],
                "correcta": 0
            }
        ]
    },
    "IA": {
        "facil": [
            {
                "pregunta": "¿Cómo aprende un algoritmo de Machine Learning a reconocer patrones?",
                "opciones": ["Se lo memoriza porque viene programado de fábrica.", "Buscando en diccionarios físicos.", "Analizando miles de ejemplos y datos históricos.", "Adivinando al azar en cada intento."],
                "correcta": 2
            },
            {
                "pregunta": "¿A qué se parecen vagamente las Redes Neuronales Artificiales en su estructura básica?",
                "opciones": ["A las neuronas del cerebro humano.", "A las páginas de un libro.", "A una fila de supermercado.", "A las piezas de un motor de combustión."],
                "correcta": 0
            },
            {
                "pregunta": "¿Qué es principalmente ChatGPT?",
                "opciones": ["Un buscador de internet como Google.", "Un modelo de lenguaje en formato de chat interactivo.", "Un juego de estrategia en línea.", "Un programa para editar fotos profesionales."],
                "correcta": 1
            },
            {
                "pregunta": "Si un brazo robótico en una fábrica coloca siempre la misma pieza en un auto sin intervención humana, ¿qué está haciendo?",
                "opciones": ["Automatizando una tarea repetitiva.", "Alucinando datos.", "Aprendiendo por refuerzo.", "Hackeando el sistema."],
                "correcta": 0
            },
            {
                "pregunta": "¿Qué tipo de archivos o contenido puede crear una IA Generativa?",
                "opciones": ["Solo texto plano.", "Solo archivos de audio comprimido.", "Solo hojas de cálculo matemáticas.", "Textos, imágenes, música y videos nuevos."],
                "correcta": 3
            }
        ],
        "medio": [
            {
                "pregunta": "¿Qué diferencia al Machine Learning del software tradicional?",
                "opciones": ["El software tradicional es mucho más rápido para cualquier tarea.", "En ML la computadora descubre las reglas a partir de los datos, en vez de recibir las reglas ya programadas.", "El Machine Learning no utiliza código de programación.", "El software tradicional solo funciona si está conectado a internet."],
                "correcta": 1
            },
            {
                "pregunta": "¿Cómo se llaman las etapas internas de una Red Neuronal que procesan la información entre la entrada y la salida?",
                "opciones": ["Capas superficiales.", "Capas visibles.", "Capas ocultas (Hidden layers).", "Capas terminales."],
                "correcta": 2
            },
            {
                "pregunta": "¿Qué significan las siglas 'GPT' en ChatGPT?",
                "opciones": ["Generative Pre-trained Transformer.", "General Protocol Technology.", "Graphical Program Text.", "Global Process Turing."],
                "correcta": 0
            },
            {
                "pregunta": "¿Cuál es un beneficio clave de la Automatización con IA en comparación con la automatización clásica basada en reglas fijas?",
                "opciones": ["Que consume mucha menos energía eléctrica.", "Que puede adaptarse a cambios en el entorno y tomar decisiones ante situaciones imprevistas.", "Que nunca requiere mantenimiento de software.", "Que es completamente gratuita de implementar."],
                "correcta": 1
            },
            {
                "pregunta": "¿A qué se refiere el conceptó de 'Alucinación' en una IA generativa?",
                "opciones": ["A cuando el sistema se congela por falta de memoria RAM.", "A un efecto visual tridimensional en la pantalla.", "A cuando la IA genera información incorrecta o falsa pero la redacta con total seguridad.", "Al proceso de apagado automático por sobrecalentamiento."],
                "correcta": 2
            }
        ],
        "dificil": [
            {
                "pregunta": "En Machine Learning, ¿qué ocurre cuando un modelo sufre de 'Overfitting' (Sobreajuste)?",
                "opciones": ["El modelo es demasiado simple y no aprende nada de los datos.", "El modelo memoriza tanto los datos de entrenamiento que falla al intentar predecir con datos nuevos.", "El modelo borra su propia base de datos por seguridad.", "El algoritmo tarda demasiados días en terminar de procesar."],
                "correcta": 1
            },
            {
                "pregunta": "¿Qué algoritmo se utiliza principalmente para entrenar redes neuronales ajustando los pesos según el error obtenido?",
                "opciones": ["Backpropagation (Retropropagación).", "Algoritmo de Dijkstra.", "Ordenamiento Burbuja (Bubble Sort).", "Búsqueda Binaria Indexada."],
                "correcta": 0
            },
            {
                "pregunta": "¿Cuál es la tecnología o arquitectura base que permitió el desarrollo de ChatGPT y sus capacidades actuales?",
                "opciones": ["Redes Neuronales Convolucionales (CNN).", "Máquinas de Vectores de Soporte (SVM).", "Arquitectura Transformer (Transformadores).", "Filtros de Bayes Markovianos."],
                "correcta": 2
            },
            {
                "pregunta": "¿Qué es la 'RPA' (Automatización Robótica de Procesos) cuando se combina con Inteligencia Artificial?",
                "opciones": ["Un robot físico que limpia servidores.", "Un sistema que solo copia y pega archivos de texto simples.", "Una técnica para hackear plataformas web mediante bots masivos.", "Automatización Inteligente que imita acciones humanas en software e interpreta pantallas complejas."],
                "correcta": 3
            },
            {
                "pregunta": "¿Qué tipo de modelos matemáticos compiten entre sí (un generador y un discriminador) para crear imágenes realistas en IA generativa?",
                "opciones": ["Modelos de Regresión Logística Lineal.", "Redes Generativas Antagónicas (GANs).", "Árboles de Decisión Profundos.", "Redes Neuronales Recurrentes (RNN)."],
                "correcta": 1
            }
        ]
    },
    "Linux": {
        "facil": [
            {
                "pregunta": "¿Qué es Linux principalmente?",
                "opciones": ["Un antivirus creado por Microsoft.", "Un sistema operativo de código abierto.", "Un programa para editar videos.", "Un tipo de memoria RAM."],
                "correcta": 1
            },
            {
                "pregunta": "¿Qué comando se utiliza para listar archivos y carpetas en Linux?",
                "opciones": ["ls", "dirlinux", "openfiles", "showfolder"],
                "correcta": 0
            },
            {
                "pregunta": "¿Qué representa el símbolo '/' en Linux?",
                "opciones": ["Un archivo oculto del sistema.", "Un usuario administrador.", "El directorio raíz del sistema.", "Un disco duro externo."],
                "correcta": 2
            },
            {
                "pregunta": "¿Qué comando se utiliza para cambiar de directorio?",
                "opciones": ["move", "changepath", "switchdir", "cd"],
                "correcta": 3
            },
            {
                "pregunta": "¿Qué tipo de sistema es Linux?",
                "opciones": ["Exclusivo para videojuegos.", "Multiusuario y multitarea.", "Diseñado solo para celulares.", "Privado y totalmente cerrado."],
                "correcta": 1
            }
        ],
        "medio": [
            {
                "pregunta": "¿Qué comando permite crear una nueva carpeta en Linux?",
                "opciones": ["mkdir", "newfolder", "makedirfile", "foldercreate"],
                "correcta": 0
            },
            {
                "pregunta": "¿Qué hace el comando 'chmod'?",
                "opciones": ["Elimina archivos dañados.", "Reinicia permisos automáticamente.", "Modifica permisos de archivos y carpetas.", "Crea usuarios root."],
                "correcta": 2
            },
            {
                "pregunta": "¿Qué usuario tiene control total del sistema en Linux?",
                "opciones": ["adminlinux", "root", "superpc", "masteruser"],
                "correcta": 1
            },
            {
                "pregunta": "¿Qué comando muestra la ruta actual del directorio?",
                "opciones": ["whereami", "locate", "pathdir", "pwd"],
                "correcta": 3
            },
            {
                "pregunta": "¿Qué gestor de paquetes utiliza Ubuntu y Debian?",
                "opciones": ["APT", "InstallEX", "DNF-Windows", "PackSystem"],
                "correcta": 0
            }
        ],
        "dificil": [
            {
                "pregunta": "¿Qué comando se utiliza para buscar texto dentro de archivos en Linux?",
                "opciones": ["searchtxt", "grep", "filehunt", "textscan"],
                "correcta": 1
            },
            {
                "pregunta": "¿Qué significa que Linux sea 'Open Source'?",
                "opciones": ["Que su código fuente puede ser modificado y distribuido.", "Que Linux solo funciona online.", "Que no necesita licencia.", "Que únicamente empresas pueden usarlo."],
                "correcta": 0
            },
            {
                "pregunta": "¿Qué comando permite cambiar el propietario de un archivo?",
                "opciones": ["owneredit", "chmoduser", "chown", "fileadmin"],
                "correcta": 2
            },
            {
                "pregunta": "¿Qué sistema de permisos utiliza Linux principalmente?",
                "opciones": ["Seguridad por huella digital.", "Acceso mediante IP dinámica.", "Claves de hardware interno.", "Permisos de lectura, escritura y ejecución."],
                "correcta": 3
            },
            {
                "pregunta": "¿Qué componente de Linux actúa como núcleo del sistema operativo?",
                "opciones": ["Bash Ultimate", "Kernel", "Linux Loader", "Terminal Engine"],
                "correcta": 1
            }
        ]
    },
    "Desarrollo": {
        "facil": [
            {
                "pregunta": "¿Qué significa HTML?",
                "opciones": ["Hyper Trainer Marking Language", "Hyper Text Markup Language", "High Text Machine Language", "Hyper Tool Multi Language"],
                "correcta": 1
            },
            {
                "pregunta": "¿Cuál de estos lenguajes se usa principalmente para estilos en páginas web?",
                "opciones": ["Python", "Java", "CSS", "SQL"],
                "correcta": 2
            },
            {
                "pregunta": "¿Qué símbolo se usa normalmente para comentar una línea en Python?",
                "opciones": ["//", "", "#", "**"],
                "correcta": 2
            },
            {
                "pregunta": "¿Qué hace una base de datos?",
                "opciones": ["Diseña imágenes", "Almacena y organiza información", "Compila programas", "Crea redes sociales"],
                "correcta": 1
            },
            {
                "pregunta": "¿Cuál de estos es un sistema operativo?",
                "opciones": ["Git", "Linux", "MySQL", "JavaScript"],
                "correcta": 1
            }
        ],
        "medio": [
            {
                "pregunta": "¿Qué comando de Git se utiliza para guardar cambios en el repositorio local?",
                "opciones": ["git push", "git commit", "git clone", "git branch"],
                "correcta": 1
            },
            {
                "pregunta": "¿Qué estructura se usa para repetir instrucciones en programación?",
                "opciones": ["Condicional", "Variable", "Bucle", "Clase"],
                "correcta": 2
            },
            {
                "pregunta": "¿Qué significa SQL?",
                "opciones": ["Structured Query Language", "Simple Query Link", "System Question Language", "Sequential Quick Language"],
                "correcta": 0
            },
            {
                "pregunta": "¿Qué paradigma se basa en objetos y clases?",
                "opciones": ["Programación funcional", "Programación orientada a objetos", "Programación lógica", "Programación estructurada"],
                "correcta": 1
            },
            {
                "pregunta": "¿Qué protocolo se usa normalmente para navegar páginas web?",
                "opciones": ["FTP", "SMTP", "HTTP", "SSH"],
                "correcta": 2
            }
        ],
        "dificil": [
            {
                "pregunta": "¿Qué estructura de datos utiliza el principio FIFO?",
                "opciones": ["Pila", "Árbol", "Cola", "Grafo"],
                "correcta": 2
            },
            {
                "pregunta": "¿Cuál es la complejidad temporal promedio de búsqueda en una tabla hash bien implementada?",
                "opciones": ["O(n²)", "O(log n)", "O(n)", "O(1)"],
                "correcta": 3
            },
            {
                "pregunta": "¿Qué hace el proceso de compilación?",
                "opciones": ["Ejecuta directamente el programa", "Convierte código fuente en código máquina o ejecutable", "Diseña interfaces gráficas", "Almacena datos en memoria RAM"],
                "correcta": 1
            },
            {
                "pregunta": "¿Cuál de estos patrones separa lógica, interfaz y control?",
                "opciones": ["Singleton", "Factory", "MVC", "Observer"],
                "correcta": 2
            },
            {
                "pregunta": "¿Qué comando SQL se usa para combinar filas de dos tablas relacionadas?",
                "opciones": ["MERGE", "JOIN", "CONNECT", "UNION ONLY"],
                "correcta": 1
            }
        ]
    }
}