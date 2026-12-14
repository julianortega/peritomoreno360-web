"""Textos de las páginas de servicio, zonas y guías de Rumbo Norte (SEO, Marketing 14/12/2026).

Cada servicio: slug, palabra clave del H1, title, description, entradilla, bloques (h2 + párrafos o lista),
qué incluye, FAQ. Todo honesto: nada de reseñas, años de experiencia ni urgencias 24 h que no damos.
Precios: 20 €/h de mano de obra y 20 € de desplazamiento, sin IVA. En el diagnóstico solo se cobra el desplazamiento.
"""

PRECIO_FAQ = ("¿Cuánto cuesta?",
              "La mano de obra son 20 € la hora y el desplazamiento 20 € por visita, sin IVA (21 % no incluido). "
              "Si solo hay que ir a ver qué pasa, únicamente se cobra el desplazamiento. Los materiales van aparte y "
              "siempre te damos el precio cerrado antes de empezar.")
ZONA_FAQ = ("¿Dónde trabajáis?",
            "En todo Madrid capital y en los municipios de alrededor, como Majadahonda, Pozuelo de Alarcón, Las Rozas "
            "o Boadilla del Monte. Si estás más lejos, pregúntanos.")

SERVICIOS = [
    {
        "slug": "manitas-madrid", "icono": "llave", "card": "Manitas",
        "h1": "Manitas en Madrid",
        "title": "Manitas en Madrid desde 20 €/h | Rumbo Norte",
        "desc": "Manitas en Madrid para arreglos de casa, oficina o local: cuadros, estanterías, grifos, puertas, enchufes. 20 €/h, presupuesto previo y sin sorpresas.",
        "lead": "Esos arreglos pequeños que se van acumulando: colgar, ajustar, cambiar, montar. Un manitas que llega con herramienta, lo deja hecho y te dice el precio antes de empezar.",
        "bloques": [
            ("Qué hace un manitas", [
                "Un manitas resuelve en una visita los trabajos que no necesitan una obra: colgar cuadros, espejos o lámparas, "
                "montar estanterías, cambiar un grifo o un mecanismo de cisterna, ajustar puertas que rozan, sellar con silicona "
                "una bañera, cambiar enchufes o interruptores, poner una cortina o un estor.",
                "Lo normal es juntar varios arreglos en la misma visita. Así pagas un solo desplazamiento y aprovechas cada hora.",
            ]),
            ("Cómo trabajamos", [
                "Nos cuentas lo que necesitas por WhatsApp, teléfono o el formulario, mejor con una foto. Te decimos cuánto tiempo "
                "calculamos y qué material hace falta. Si hay que verlo antes, vamos y en ese diagnóstico solo se cobra el desplazamiento.",
                "Al terminar te mandamos qué se ha hecho, con fotos, y la factura.",
            ]),
        ],
        "incluye": ["Colgar cuadros, espejos, baldas y lámparas", "Montaje de muebles y estanterías", "Grifos, cisternas y silicona",
                    "Enchufes, interruptores y bombillas", "Ajuste de puertas, bisagras y manillas", "Cortinas, estores y barras"],
        "faq": [
            ("¿Puedo juntar varios arreglos en una visita?", "Sí, y es lo que recomendamos. Haz una lista y nos la mandas: calculamos el tiempo total y pagas un solo desplazamiento."),
            ("¿Traéis el material?", "Llevamos tacos, tornillería y lo básico. Si hace falta algo concreto (un grifo, una lámpara), te decimos qué comprar o lo compramos nosotros y va aparte en la factura."),
            PRECIO_FAQ, ZONA_FAQ,
        ],
    },
    {
        "slug": "electricista-madrid", "icono": "rayo", "card": "Electricista",
        "h1": "Electricista en Madrid",
        "title": "Electricista en Madrid: averías, enchufes y LED | Rumbo Norte",
        "desc": "Electricista en Madrid para averías, enchufes, puntos de luz, cuadros y cambio a LED en casas, oficinas y locales. 20 €/h y presupuesto antes de empezar.",
        "lead": "Saltan los plomos, un enchufe que no da corriente, una luz que parpadea o quieres pasar todo a LED. Lo revisamos, te explicamos qué pasa y lo dejamos funcionando.",
        "bloques": [
            ("Averías y pequeñas instalaciones", [
                "Buscamos el origen de las averías: diferencial que salta, circuito sin corriente, mecanismos quemados o empalmes flojos. "
                "Añadimos o movemos puntos de luz y enchufes, cambiamos mecanismos y colocamos lámparas y focos.",
                "En locales y oficinas también revisamos cuadros, rotulamos circuitos para que sepas qué es cada uno y cambiamos "
                "la iluminación a LED, que gasta bastante menos.",
            ]),
            ("Seguridad primero", [
                "Antes de tocar nada cortamos y comprobamos la tensión. Si lo que vemos necesita un boletín o una reforma de la "
                "instalación, te lo decimos claro y lo coordinamos con un instalador autorizado.",
            ]),
        ],
        "incluye": ["Averías y diferenciales que saltan", "Enchufes, interruptores y puntos de luz", "Lámparas, focos y tiras LED",
                    "Revisión y rotulado de cuadros", "Cambio de iluminación a LED", "Extractores y timbres"],
        "faq": [
            ("Me salta el diferencial, ¿qué hago?", "Desenchufa todo, sube el diferencial y ve enchufando aparato por aparato hasta que salte. Si salta sin nada enchufado, es la instalación: avísanos. Lo tienes explicado en nuestra guía."),
            ("¿Hacéis boletines o certificados?", "Cuando un trabajo lo necesita, lo coordinamos con un instalador autorizado y te lo decimos antes de empezar."),
            PRECIO_FAQ, ZONA_FAQ,
        ],
        "guia": "que-hacer-si-salta-el-diferencial",
    },
    {
        "slug": "fontanero-madrid", "icono": "gota", "card": "Fontanero",
        "h1": "Fontanero en Madrid",
        "title": "Fontanero en Madrid: fugas, grifos y desatascos | Rumbo Norte",
        "desc": "Fontanero en Madrid para fugas, goteos, grifos, cisternas, desatascos y calentadores. 20 €/h, desplazamiento 20 € y precio cerrado antes de empezar.",
        "lead": "Un grifo que gotea, una cisterna que no para, un fregadero atascado o una mancha de humedad que crece. Venimos, encontramos el origen y lo arreglamos.",
        "bloques": [
            ("Lo que más arreglamos", [
                "Cambio de grifos y monomandos, mecanismos de cisterna, latiguillos y llaves de paso. Sellado de platos de ducha y "
                "bañeras. Desatascos de fregaderos, lavabos y duchas. Instalación de lavadoras y lavavajillas.",
                "En locales y restaurantes, también grifos de barra, fregaderos industriales y conexiones de máquinas.",
            ]),
            ("Fugas y humedades", [
                "Si hay una fuga escondida, lo primero es localizarla sin romper de más. Te decimos qué hay que abrir y por qué, y "
                "el precio, antes de hacerlo. Si hace falta reponer azulejo o pintura, lo hacemos también.",
            ]),
        ],
        "incluye": ["Grifos, monomandos y llaves de paso", "Cisternas y mecanismos", "Desatascos de fregaderos, lavabos y duchas",
                    "Sellado de bañeras y platos de ducha", "Instalación de lavadoras y lavavajillas", "Termos y calentadores eléctricos"],
        "faq": [
            ("¿Venís el mismo día?", "Depende de la agenda. Escríbenos con una foto y te decimos cuándo podemos ir. Mientras, cierra la llave de paso si hay una fuga."),
            ("¿Cambiáis calentadores de gas?", "Los termos eléctricos sí. Para calderas y calentadores de gas trabajamos con un técnico autorizado y lo coordinamos nosotros."),
            PRECIO_FAQ, ZONA_FAQ,
        ],
    },
    {
        "slug": "pintor-madrid", "icono": "rodillo", "card": "Pintor",
        "h1": "Pintor en Madrid",
        "title": "Pintor en Madrid: pisos, locales y repasos | Rumbo Norte",
        "desc": "Pintor en Madrid para pisos, habitaciones, techos, locales y oficinas. Repasos, alisado de gotelé y acabados limpios. Presupuesto cerrado antes de empezar.",
        "lead": "Una habitación, el piso entero antes de alquilar o el local antes de abrir. Protegemos, pintamos y lo dejamos limpio.",
        "bloques": [
            ("Cómo lo hacemos", [
                "Tapamos suelos y muebles, reparamos grietas y agujeros, lijamos y damos la imprimación que haga falta antes de pintar. "
                "Para pisos y oficinas usamos pintura plástica lavable; para cocinas y baños, pintura antimoho.",
                "En locales y restaurantes podemos pintar fuera del horario de apertura para no cortar el servicio.",
            ]),
            ("Cómo calculamos el precio", [
                "Lo calculamos por horas (20 €/h) más la pintura. Con las medidas o unas fotos de las paredes te damos el precio "
                "cerrado antes de empezar, con los días que vamos a tardar.",
            ]),
        ],
        "incluye": ["Paredes y techos de pisos y oficinas", "Repasos, grietas y desconchones", "Pintura antimoho en cocinas y baños",
                    "Puertas y rodapiés", "Locales antes de abrir o tras una reforma", "Alisado de gotelé"],
        "faq": [
            ("¿Tengo que vaciar la habitación?", "No hace falta. Juntamos los muebles en el centro y los tapamos. Lo frágil o de valor, mejor que lo guardes tú."),
            ("¿Cuánto se tarda en pintar un piso?", "Un piso de dos habitaciones suele llevar entre dos y cuatro días, según el estado de las paredes y si hay que alisar."),
            PRECIO_FAQ, ZONA_FAQ,
        ],
    },
    {
        "slug": "carpintero-madrid", "icono": "sierra", "card": "Carpintero",
        "h1": "Carpintero en Madrid",
        "title": "Carpintero en Madrid: puertas, armarios y ajustes | Rumbo Norte",
        "desc": "Carpintero en Madrid para ajustar puertas, cambiar bisagras y manillas, arreglar armarios y cajones y hacer baldas a medida. 20 €/h y presupuesto previo.",
        "lead": "Puertas que rozan o no cierran, cajones que se salen, armarios descolgados o una balda a medida que no encuentras hecha.",
        "bloques": [
            ("Arreglos de carpintería", [
                "Ajustamos y cepillamos puertas, cambiamos bisagras, manillas y cerraduras de paso, arreglamos guías de cajones y "
                "puertas de armario, y reponemos rodapiés y tapajuntas.",
                "También hacemos baldas, estantes y pequeños muebles a medida, y en locales arreglamos mobiliario de sala y barra.",
            ]),
        ],
        "incluye": ["Ajuste de puertas que rozan o no cierran", "Bisagras, manillas y cerraduras de paso", "Cajones, guías y puertas de armario",
                    "Baldas y estantes a medida", "Rodapiés y tapajuntas", "Mobiliario de locales y restaurantes"],
        "faq": [
            ("¿Hacéis muebles a medida grandes, como un armario empotrado?", "Para piezas grandes te damos presupuesto con un taller de confianza y nosotros lo coordinamos y lo montamos."),
            PRECIO_FAQ, ZONA_FAQ,
        ],
    },
    {
        "slug": "montaje-muebles-madrid", "icono": "caja", "card": "Montaje de muebles",
        "h1": "Montaje de muebles en Madrid",
        "title": "Montaje de muebles en Madrid (IKEA y otros) | Rumbo Norte",
        "desc": "Montaje de muebles en Madrid: IKEA, Leroy Merlin, Conforama o cualquier tienda. Armarios, camas, cocinas pequeñas y anclaje a pared. 20 €/h.",
        "lead": "Te llegan las cajas y no tienes tiempo ni ganas. Montamos, anclamos a la pared lo que haga falta y nos llevamos los cartones si quieres.",
        "bloques": [
            ("Qué montamos", [
                "Armarios, camas, cómodas, estanterías, escritorios, muebles de baño, mesas y sillas de terraza. Muebles de IKEA, "
                "Leroy Merlin, Conforama, Maisons du Monde o cualquier otra tienda.",
                "Anclamos a la pared los muebles altos (armarios y estanterías) para que no puedan volcar: es lo que recomiendan "
                "los propios fabricantes, sobre todo si hay niños en casa.",
            ]),
            ("Cuánto tarda", [
                "Una cómoda o una cama sencilla suele llevar una hora o menos. Un armario grande con puertas correderas, entre dos y "
                "cuatro horas. Mándanos la lista con los modelos y te damos el precio antes de ir.",
            ]),
        ],
        "incluye": ["Armarios, camas y cómodas", "Estanterías y escritorios", "Muebles de baño y espejos",
                    "Anclaje a pared de muebles altos", "Mobiliario de oficina y terraza", "Retirada de cartones"],
        "faq": [
            ("¿Desmontáis muebles para una mudanza?", "Sí, desmontamos y volvemos a montar en la casa nueva."),
            PRECIO_FAQ, ZONA_FAQ,
        ],
    },
    {
        "slug": "aire-acondicionado-madrid", "icono": "nieve", "card": "Aire acondicionado",
        "h1": "Aire acondicionado en Madrid: mantenimiento y limpieza",
        "title": "Mantenimiento y limpieza de aire acondicionado en Madrid | Rumbo Norte",
        "desc": "Limpieza y mantenimiento de aire acondicionado en Madrid: filtros, splits, desagües y extracción en casas, oficinas y restaurantes. 20 €/h.",
        "lead": "Un aparato sucio enfría peor, gasta más y huele. Limpiamos filtros y unidades, revisamos el desagüe y te decimos si necesita algo más.",
        "bloques": [
            ("Mantenimiento de splits y conductos", [
                "Limpiamos filtros y baterías, desinfectamos la unidad interior, revisamos la bandeja y el desagüe para que no gotee, "
                "y comprobamos que la unidad exterior ventila bien.",
                "Lo ideal es hacerlo antes del verano y, en locales con mucho uso, también antes del invierno si se usa como calefacción.",
            ]),
            ("Extracción y cámaras en hostelería", [
                "En restaurantes limpiamos filtros de campana, revisamos extractores y vigilamos cámaras frigoríficas. "
                "La carga de gas y las instalaciones nuevas las coordinamos con un frigorista autorizado.",
            ]),
        ],
        "incluye": ["Limpieza de filtros y unidades interiores", "Revisión de desagües y goteos", "Comprobación de la unidad exterior",
                    "Filtros de campana y extractores", "Revisión de cámaras frigoríficas", "Coordinación con frigorista autorizado"],
        "faq": [
            ("¿Cargáis gas?", "La manipulación de gases refrigerantes la hace un frigorista con carné. Nosotros lo coordinamos y tú tienes un solo contacto."),
            ("¿Cada cuánto hay que limpiar el aire acondicionado?", "En casa, una vez al año antes del verano. En locales y oficinas con mucho uso, dos veces al año."),
            PRECIO_FAQ, ZONA_FAQ,
        ],
    },
    {
        "slug": "mantenimiento-comunidades-madrid", "icono": "edificio", "card": "Comunidades de vecinos",
        "h1": "Mantenimiento de comunidades de vecinos en Madrid",
        "title": "Mantenimiento de comunidades de vecinos en Madrid | Rumbo Norte",
        "desc": "Mantenimiento de comunidades en Madrid: portales, escaleras, garajes, iluminación y pequeñas reparaciones, con un contacto fijo para el administrador.",
        "lead": "Un solo contacto para el administrador y los vecinos. Revisamos las zonas comunes, arreglamos lo que falla y mandamos un parte con fotos de cada visita.",
        "bloques": [
            ("Qué cubrimos", [
                "Iluminación de portales, escaleras y garajes (y cambio a LED con detectores), puertas de portal y cerraduras, "
                "buzones, pintura de zonas comunes, pequeñas reparaciones de albañilería, bajantes y desagües.",
            ]),
            ("Plan de mantenimiento", [
                "Con el plan preventivo pasamos cada cierto tiempo a revisar las zonas comunes y arreglar lo pequeño antes de que "
                "se convierta en una derrama. Cada visita queda registrada con fotos para que el administrador la pueda enseñar en la junta.",
                "Los servicios que piden empresa autorizada (ascensores, contraincendios, gas) los coordinamos con sus mantenedores.",
            ]),
        ],
        "incluye": ["Iluminación de portales, escaleras y garajes", "Puertas, cerraduras y buzones", "Pintura de zonas comunes",
                    "Bajantes, desagües y humedades", "Revisiones periódicas con parte y fotos", "Un contacto fijo para el administrador"],
        "faq": [
            ("¿Trabajáis con administradores de fincas?", "Sí. Les damos un contacto fijo, presupuesto previo de cada trabajo y parte con fotos para la comunidad."),
            ("¿Cuánto cuesta el plan preventivo?", "Desde 49 € al mes, según el tamaño del edificio y la frecuencia de las visitas. Te lo calculamos sin compromiso."),
            PRECIO_FAQ, ZONA_FAQ,
        ],
    },
    {
        "slug": "mantenimiento-restaurantes-madrid", "icono": "olla", "card": "Restaurantes y hostelería",
        "h1": "Mantenimiento de restaurantes en Madrid",
        "title": "Mantenimiento de restaurantes y hostelería en Madrid | Rumbo Norte",
        "desc": "Mantenimiento de restaurantes, bares y dark kitchens en Madrid: maquinaria de hostelería, cámaras, extracción, fontanería y aperturas. Sabemos lo que es una avería en servicio.",
        "lead": "Rumbo Norte nace de mantener nuestros propios restaurantes. Sabemos lo que cuesta que falle una plancha un viernes a las nueve, así que cuidamos tu local para que no pase.",
        "bloques": [
            ("Maquinaria de hostelería", [
                "Revisamos y reparamos planchas, freidoras, hornos, lavavajillas, cafeteras, botelleros y cámaras. Cambiamos juntas, "
                "resistencias y termostatos, y si la avería necesita al servicio técnico de la marca, lo coordinamos nosotros.",
            ]),
            ("Dark kitchens y cocinas de delivery", [
                "Una cocina de delivery no puede parar: cada hora cerrada son pedidos perdidos en las apps. Hacemos mantenimiento "
                "preventivo de la cocina, vigilamos cámaras y extracción, y atendemos averías fuera del horario de servicio.",
            ]),
            ("Aperturas y puesta a punto", [
                "Antes de abrir un local hay mil cosas: luz, enchufes para la maquinaria, fregaderos, pintura, mobiliario, rótulos. "
                "Te ayudamos a dejarlo todo listo con un solo contacto y un calendario claro.",
            ]),
        ],
        "incluye": ["Planchas, freidoras, hornos y lavavajillas", "Cámaras y botelleros", "Campanas, filtros y extracción",
                    "Fontanería de barra y cocina", "Mantenimiento preventivo de dark kitchens", "Puesta a punto para aperturas"],
        "faq": [
            ("¿Trabajáis fuera del horario de apertura?", "Sí. Para no cortar el servicio, muchos trabajos los hacemos antes de abrir o después de cerrar."),
            ("¿Tenéis plan de mantenimiento para restaurantes?", "Sí, desde 49 € al mes por local. Incluye revisiones periódicas de maquinaria, cámaras y extracción, con parte y fotos."),
            PRECIO_FAQ, ZONA_FAQ,
        ],
        "guia": "checklist-mantenimiento-restaurante",
    },
]

ZONAS_MADRID = ["Centro", "Arganzuela", "Retiro", "Salamanca", "Chamartín", "Tetuán", "Chamberí", "Fuencarral-El Pardo",
                "Moncloa-Aravaca", "Latina", "Carabanchel", "Usera", "Puente de Vallecas", "Moratalaz", "Ciudad Lineal",
                "Hortaleza", "Villaverde", "Villa de Vallecas", "Vicálvaro", "San Blas-Canillejas", "Barajas"]
ZONAS_ALREDEDOR = ["Majadahonda", "Pozuelo de Alarcón", "Las Rozas", "Boadilla del Monte"]

GUIAS = [
    {
        "slug": "precio-manitas-madrid",
        "titulo": "¿Cuánto cuesta un manitas en Madrid?",
        "title": "¿Cuánto cuesta un manitas en Madrid? Precios por hora y ejemplos",
        "desc": "Cuánto cuesta un manitas en Madrid: precio por hora, desplazamiento, ejemplos de trabajos y cómo ahorrar juntando arreglos.",
        "intro": "El precio de un manitas depende de tres cosas: la hora de trabajo, el desplazamiento y el material. Te explicamos cómo se calcula y qué cuestan los trabajos más habituales con nuestras tarifas.",
        "secciones": [
            ("Cómo se calcula el precio", [
                "La mayoría de manitas cobra por horas más un desplazamiento por visita. En Rumbo Norte la hora son 20 € y el "
                "desplazamiento 20 €, sin IVA. El material va aparte y siempre te damos el precio cerrado antes de empezar.",
                "Desconfía de los precios que no dicen si llevan IVA o desplazamiento: la factura final puede ser muy distinta.",
            ]),
            ("Ejemplos con nuestras tarifas", [
                "Colgar tres cuadros y un espejo, en torno a una hora: 20 € + 20 € de desplazamiento = 40 € + IVA.",
                "Cambiar un grifo de lavabo, alrededor de una hora: 40 € + IVA, más el grifo.",
                "Montar un armario grande de dos puertas, entre dos y tres horas: de 60 a 80 € + IVA.",
                "Son tiempos orientativos: cada caso lo valoramos antes con fotos.",
            ]),
            ("Cómo ahorrar", [
                "Junta varios arreglos en la misma visita: pagas un solo desplazamiento. Manda fotos antes, así vamos con el material "
                "justo y no hay que volver. Y si tienes un local, un plan de mantenimiento sale más barato que ir apagando fuegos.",
            ]),
        ],
    },
    {
        "slug": "checklist-mantenimiento-restaurante",
        "titulo": "Checklist de mantenimiento de un restaurante",
        "title": "Checklist de mantenimiento de un restaurante: diario, semanal y mensual",
        "desc": "Lista de mantenimiento para restaurantes y dark kitchens: qué revisar cada día, cada semana, cada mes y cada año para evitar averías en servicio.",
        "intro": "La mayoría de averías en cocina se ven venir. Esta es la lista que usamos en nuestros propios locales para que no nos pillen en mitad del servicio.",
        "secciones": [
            ("Cada día", [
                "Apuntar la temperatura de cámaras y congeladores al abrir y al cerrar. Limpiar planchas y freidoras y comprobar que "
                "el lavavajillas llega a temperatura. Mirar que no haya goteos bajo fregaderos y máquinas.",
            ]),
            ("Cada semana", [
                "Limpiar los filtros de la campana. Revisar las gomas de las puertas de cámara: si no cierran bien, la cámara trabaja "
                "el doble. Descalcificar la cafetera según el fabricante. Comprobar sifones y desagües de suelo.",
            ]),
            ("Cada mes", [
                "Limpiar los condensadores de cámaras y botelleros (el polvo es la primera causa de que se calienten). Revisar "
                "enchufes y cables de la maquinaria. Cambiar el aceite de la freidora con la frecuencia que toque y revisar la resistencia.",
            ]),
            ("Cada año", [
                "Limpieza profesional de conductos de extracción, revisión de extintores por empresa autorizada, mantenimiento del "
                "aire acondicionado y revisión del cuadro eléctrico. Apúntalo en el calendario para que no se pase.",
            ]),
        ],
    },
    {
        "slug": "que-hacer-si-salta-el-diferencial",
        "titulo": "Qué hacer si salta el diferencial",
        "title": "Qué hacer si salta el diferencial: paso a paso | Rumbo Norte",
        "desc": "Si salta el diferencial y no puedes subirlo, sigue estos pasos para encontrar el aparato o circuito culpable de forma segura, y cuándo llamar a un electricista.",
        "intro": "El diferencial salta cuando detecta una fuga de corriente. Es una protección para ti: no lo puentees nunca. Así puedes encontrar qué lo provoca.",
        "secciones": [
            ("Paso a paso", [
                "1. Desenchufa todos los aparatos de la casa o del local.",
                "2. Baja todos los automáticos (los interruptores pequeños del cuadro).",
                "3. Sube el diferencial. Si no aguanta arriba con todo bajado, el problema está en la instalación: llama a un electricista.",
                "4. Si aguanta, sube los automáticos de uno en uno. Cuando salte, ya sabes qué circuito es.",
                "5. Con ese circuito encendido, ve enchufando los aparatos de esa zona de uno en uno. El que lo haga saltar es el culpable.",
            ]),
            ("Culpables habituales", [
                "Lavadoras, lavavajillas, hornos y termos (por la humedad o una resistencia dañada), regletas viejas y enchufes "
                "exteriores o de terraza después de llover.",
            ]),
            ("Cuándo llamar a un electricista", [
                "Si salta sin nada enchufado, si huele a quemado, si ves un enchufe ennegrecido o si salta cada pocos días sin causa "
                "clara. No abras el cuadro ni toques cables: avísanos y lo revisamos.",
            ]),
        ],
    },
]
