import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog
import re
from collections import Counter

# PALABRAS POSITIVAS EXTENDIDAS
POSITIVAS = {
    # Básicas positivas
    "bueno", "excelente", "maravilloso", "fantástico", "genial", "increíble",
    "perfecto", "hermoso", "feliz", "alegre", "amor", "amo", "amando", "amable", 
    "bonito", "dulce", "lindo", "magnífico", "precioso", "radiante", "contento", 
    "gratitud", "gracias", "sonrisa", "sonreír", "risas", "reír", "optimista", 
    "esperanza", "victoria", "éxito", "logro", "triunfo", "ganador", "valiente", 
    "valentía", "fuerte", "alegría", "divertido", "diversión", "mejor", "mejorar", 
    "progreso", "avance",
    
    # Más emociones positivas
    "joya", "juguetón", "placer", "satisfecho", "satisfacción", "complacencia",
    "complacido", "regocijo", "gozo", "jubilación", "júbilo", "euforia", "éxtasis",
    "dicha", "ventura", "buenaventura", "bendición", "bendito", "bendecido",
    "afortunado", "suerte", "suertudo", "felicidad", "jadeante", "elevado",
    
    # Amor y afecto extendido
    "amado", "amada", "amante", "adorable", "adorar", "adora", "adorado",
    "adorada", "cariño", "cariñoso", "tierno", "ternura", "afecto", "afectuoso",
    "lindeza", "lindísimo", "belleza", "bello", "hermosura", "querencia",
    "querer", "te amo", "te quiero", "te adoro", "amor verdadero",
    
    # Éxito y logros
    "exitoso", "logrado", "conseguido", "conseguir", "triunfador", "triunfante",
    "ganar", "ganancia", "victorioso", "conquista", "conquistador", "premio",
    "galardonado", "premiado", "honrado", "honor", "honra", "honroso", "gloria",
    "glorioso", "elogio", "elogiado", "alabanza", "alabado", "aplauso",
    
    # Esperanza
    "esperanzado", "esperanzador", "ilusión", "ilusionado", "ilusionante",
    "posibilidad", "potencial", "promesa", "prometedor", "futuro", "destino",
    "propósito", "meta", "objetivo", "aspiración", "sueño", "soñador",
    
    # Modismos mexicanos
    "chido", "padre", "chingón", "chingona", "órale", "de lujo", "a todo dar",
    "de pelos", "bien chido", "chévere", "guay", "bien padre", "qué padre",
    "estar en la gloria", "estar como un rey", "estar que no cabe",
    "me encanta", "me fascina", "me adora", "me emociona", "me motiva",
    "me inspira", "me enciende", "me prende", "me embelesa", "me deslumbra",
    
    # Amigos y familia
    "hermano", "hermana", "compa", "compadre", "amigo", "amiga", "hermandad",
    "amistoso", "amistades", "querido", "querida", "queridísimo", "queridísima",
    "wey", "güey", "cuate", "tocayo", "colega", "compañero", "camarada",
    
    # Otros positivos
    "bravo", "bien", "muy bien", "excelentemente", "formidable", "espléndido",
    "suntuoso", "lujoso", "delicia", "delicioso", "deliciosamente", "sabroso",
    "agradable", "agradabilidad", "placer", "placentero", "gozoso", "deleite",
    "fruición", "deleitación", "apetitoso", "deseable", "deseo", "anhelado",
    "anhelo", "preferencia", "predilección", "inclinación", "gusto", "gustoso",
    "gustazo", "encantador", "encantamiento", "fascinación", "fascinador",
    "fascinante", "hechizo", "hechicería", "embrujo", "embrujador", "embrujante",
    "arrebato", "arrebatador", "apasionante", "pasión", "apasionado", "fervor",
    "fervoroso", "inspirador", "inspirado", "motivador", "motivación", "incentivo",
    "estímulo", "estímulo", "provocador", "provocante", "tentador", "tentación",
    "atracción", "atractivo", "atrayente", "encanto", "encantada", "encantado",
    "embobado", "embelesado", "cautivado", "cautivador", "seductor", "seducción",
    "seducida", "seducido", "rendida", "rendido", "subyugada", "subyugado",
    "cautivante", "fascinada", "fascinado", "enamorada", "enamorado", "novia",
    "novio", "novela", "novelero", "romántica", "romántico", "romance", "romántica",
    "idilio", "cortejo", "galantería", "galante", "cortés", "cortesía", "educado",
    "educada", "fino", "fina", "elegancia", "elegante", "distinguida", "distinguido",
    "refinada", "refinado", "culta", "culto", "cultura", "ilustrada", "ilustrado",
    "sabia", "sabio", "conocimiento", "saber", "experta", "experto", "perita",
    "perito", "maestría", "maestra", "maestro", "educadora", "educador",
    "instructora", "instructor", "guía", "guiador", "guiadora", "consejera",
    "consejero", "consejable", "consejera", "asesor", "asesora", "consultor",
    "consultora", "experta", "expertiza", "expertez", "habilidad", "hábil",
    "diestro", "diestra", "mañoso", "mañosa", "destreza", "práctico", "práctica",
    "eficacia", "eficaz", "efectividad", "efectivo", "efectiva", "capacidad",
    "capaz", "competencia", "competente", "idoneidad", "idóneo", "idónea",
    "aptitud", "apta", "apto", "adecuación", "adecuada", "adecuado", "apropiado",
    "apropiadísima", "apropiadísimo", "pertinencia", "pertinente", "relevancia",
    "relevante", "significancia", "significante", "importante", "importancia",
    "trascendencia", "trascendente", "transcendental", "capital", "principalía",
    "principala", "principal", "primacía", "primacial", "preeminencia",
    "preeminente", "supremacía", "supremo", "suprema", "máxima", "máximo",
    "culminación", "culminante", "culminador", "culminadora", "superior",
    "superioridad", "superba", "superbio", "superbia", "soberbio", "soberbía",
}

NEGATIVAS = {
    # Básicas negativas
    "malo", "horrible", "terrible", "feo", "triste", "deprimido", "odio", "asco",
    "dolor", "sufrimiento", "pena", "angustia", "ansiedad", "miedo", "vergüenza",
    "culpa", "fracaso", "derrota", "pérdida", "vacío", "soledad", "solitario",
    "depresión", "melancolía", "muerte", "morir", "roto", "destrozado", "desgarrado",
    "rechazado", "olvidado", "peor", "empeora", "enfermo", "enfermedad",
    
    # Modismos mexicanos negativos
    "chafa", "gacho", "chingado", "jodido", "jodida", "de la fregada", "bien gacho",
    "pinche", "culero", "cabrón", "cobarde", "pendejo", "pendeja", "menso",
    "mensa", "baboso", "babosa", "tarado", "tarada", "idiota", "imbécil",
    
    # Dolor y sufrimiento extendido
    "me duele", "me mata", "me rompe", "me parte", "me quiebra", "me hunde",
    "me destroza", "me desgarra", "me lacera", "me punza", "me hiela",
    "tragedia", "trágico", "infierno", "infernal", "pesadilla", "nightmarish",
    "maldición", "maldito", "maldita", "pobre", "pobreza", "desgraciado",
    "desgracia", "desdichado", "desdicha", "lamentable", "lamentación", "lamento",
    "patético", "patética", "ridículo", "ridícula", "burlable", "burlador",
    "burla", "burleta", "burleton", "mofa", "mofador", "mofadora", "mofaría",
    
    # Rechazo y abandono
    "me abandona", "me abandone", "me abandonen", "me traiciona", "me traicione",
    "me hiere", "me hieras", "me hieran", "me engaña", "me engañe", "me engañen",
    "rechazada", "rechazado", "rechazador", "rechazadora", "rechazante",
    "rechazatura", "rechazo", "rechazonada", "rechazable", "inaceptable",
    "inaceptabilidad", "inacceptable", "despreciable", "desprecio", "despreciador",
    "despreciadora", "desdeña", "desdén", "desdéñador", "desdéñadora", "desdéñadora",
    
    # Otros negativos
    "lloro", "llanto", "lágrimas", "llorar", "llore", "llores", "lloren",
    "llorón", "llorona", "lloriqueo", "lloriquear", "lloriquera", "lloriquería",
    "tristeza", "tristemente", "tristío", "tristía", "tristecica", "tristecilla",
    "aflicción", "afligida", "afligido", "afligidor", "afligidora", "aflictiva",
    "aflictivo", "angustiada", "angustiado", "angustiador", "angustiadora",
    "angustiante", "angustiosidad", "angustiosidad", "angustiosamente", "angustiosidad",
    "ansiedad", "ansiosa", "ansiosidad", "ansiosamente", "ansiosidad",
    "asustada", "asustado", "asustador", "asustadora", "asustante", "asustadera",
    "asustadizo", "asustadiza", "espanto", "espantada", "espantado", "espantador",
    "espantadora", "espantante", "espantajo", "espantapájaros", "espantadera",
    "espantadizo", "espantadiza", "espantosidad", "espantosidad", "espantosamente",
    "espantosidad", "espantosa", "espantoso", "terrorífica", "terrorífico",
    "terrorismo", "terrorista", "terrorista", "terrorista", "terrorista",
    "horror", "horrenda", "horrendo", "horrendamente", "horribilidad",
    "horribilitad", "horribilmente", "horribilitad", "horrible", "horriblemente",
    "horripilancia", "horripilancia", "horripilancia", "horripilante",
    "horripilantemente", "horripilancia", "horripilancia",
    
    # Enfermedad y debilidad
    "enfermo", "enferma", "enfermedad", "enfermiza", "enfermizo", "enfermería",
    "enfermedades", "dolencia", "dolencias", "achaque", "achaques", "achacosidad",
    "achacos", "achacosamente", "achacosidad", "mal", "males", "malenf",
    "maleante", "maleanía", "malecía", "malecía", "maledencia", "maledición",
    "maleditamente", "maleditancia", "maleditancia", "maleditancia", "maleditamente",
    "malestar", "malestancia", "malestar", "malestar", "malestar",
    "dolencia", "dolencias", "dolencia", "dolencias", "dolencias",
    "padecer", "padecedor", "padecedora", "padecencia", "padecencia",
    "padeció", "padecerá", "padecería", "padecerías", "padecerán",
    "padeciese", "padeciera", "padecieras", "padecieran", "padecieran",
    
    # Fracaso y derrota
    "fracasada", "fracasado", "fracaso", "fracasos", "fracasador", "fracasadora",
    "fracasante", "fracasancia", "fracasancia", "fracasancia", "fracasancia",
    "derrota", "derrotas", "derrotada", "derrotado", "derrotador", "derrotadora",
    "derrotante", "derrotancia", "derrotancia", "derrotancia", "derrotancia",
    "vencida", "vencido", "vencedor", "vencedora", "vencedora", "vencedora",
    "vencedora", "vencedora", "vencedora", "vencedora", "vencedora",
}

NEGACION = {"no", "nunca", "jamás", "sin", "nadie", "ni", "nada"}
INTENSIFICADOR = {"muy", "mucho", "demasiado", "extremadamente", "sumamente", "tan", "poco"}
FRASES_POS = {"buena onda", "buena vibra", "me hace feliz", "me hace sonreír"}
FRASES_NEG = {"me duele el alma", "me rompe el corazón", "me parte el corazón", "me siento solo", "me siento vacío"}

# ANALIZADOR SIMPLIFICADO
class AnalizadorEmociones:
    def __init__(self):
        self.pos = set(POSITIVAS)
        self.neg = set(NEGATIVAS)
        self.negacion = set(NEGACION)
        self.intensif = set(INTENSIFICADOR)

    def analizar(self, texto):
        texto = texto.strip().lower()
        if not texto:
            return {"sentimiento": "NEUTRAL", "etiqueta": "NEUTRAL", "score": 0.5}

        # Dividir en líneas
        lineas = [l.strip() for l in texto.splitlines() if l.strip()]
        if not lineas:
            lineas = [s.strip() for s in re.split(r'[.!?]+', texto) if s.strip()]
        if not lineas:
            return {"sentimiento": "NEUTRAL", "etiqueta": "NEUTRAL", "score": 0.5}

        # Contar repeticiones
        repeticiones = Counter(lineas)
        total_pos = 0.0
        total_neg = 0.0

        for linea, reps in repeticiones.items():
            # Frases completas
            for frase in FRASES_POS:
                if frase in linea:
                    total_pos += 1.5
            for frase in FRASES_NEG:
                if frase in linea:
                    total_neg += 1.5

            # Tokenizar
            tokens = re.findall(r"\b[\wáéíóúñü']+\b", linea)
            if not tokens:
                continue

            # Procesar palabras
            for i, palabra in enumerate(tokens):
                # Buscar exacta o prefijo
                es_pos = palabra in self.pos or any(palabra.startswith(p) for p in self.pos if len(p) >= 4)
                es_neg = palabra in self.neg or any(palabra.startswith(p) for p in self.neg if len(p) >= 4)

                if not es_pos and not es_neg:
                    continue

                # Intensificador
                peso = 1.5 if (i > 0 and tokens[i-1] in self.intensif) else (1.25 if i > 1 and tokens[i-2] in self.intensif else 1.0)

                # Negación: agrupar consecutivas
                neg_antes = []
                for j in range(i):
                    if tokens[j] in self.negacion:
                        neg_antes.append(j)
                
                hay_negacion = False
                if neg_antes:
                    grupos = 1
                    for j in range(len(neg_antes) - 1):
                        if neg_antes[j+1] != neg_antes[j] + 1:
                            grupos += 1
                    hay_negacion = grupos % 2 == 1

                if hay_negacion:
                    es_pos, es_neg = es_neg, es_pos

                if es_pos:
                    total_pos += peso
                elif es_neg:
                    total_neg += peso

            # Repeticiones
            peso_linea = max(1.0, len(tokens)) * (1.0 + 0.6 * (reps - 1))
            total_pos *= (1.0 + (peso_linea - 1.0) / 15)
            total_neg *= (1.0 + (peso_linea - 1.0) / 15)

        if total_pos == 0 and total_neg == 0:
            return {"sentimiento": "NEUTRAL", "etiqueta": "NEUTRAL", "score": 0.5}

        suma = total_pos + total_neg
        ratio = total_pos / suma

        if ratio > 0.5:
            score = 0.5 + ratio * 0.49
            return {"sentimiento": "POSITIVO", "etiqueta": "POSITIVE", "score": float(min(0.99, score))}
        elif ratio < 0.5:
            score = 0.5 + (1.0 - ratio) * 0.49
            return {"sentimiento": "NEGATIVO", "etiqueta": "NEGATIVE", "score": float(min(0.99, score))}
        else:
            return {"sentimiento": "NEUTRAL", "etiqueta": "NEUTRAL", "score": 0.5}


# GUI SIMPLIFICADA
class VentanaEmociones:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Detector de Emociones")
        self.root.geometry("800x550")
        self.analizador = AnalizadorEmociones()
        self._crear_ui()

    def _crear_ui(self):
        frame = ttk.Frame(self.root, padding=10)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="Detector de Emociones", font=("Arial", 14, "bold")).pack(pady=5)
        ttk.Label(frame, text="Escribe o pega un texto, canción o párrafo").pack()

        ttk.Label(frame, text="Texto:").pack(anchor="w", pady=(10, 2))
        self.txt = scrolledtext.ScrolledText(frame, wrap="word", height=10, font=("Courier", 9))
        self.txt.pack(fill="both", expand=True, pady=5)

        btn_frame = ttk.Frame(frame)
        btn_frame.pack(fill="x", pady=5)
        ttk.Button(btn_frame, text="Analizar", command=self._analizar).pack(side="left", padx=2)
        ttk.Button(btn_frame, text="Limpiar", command=self._limpiar).pack(side="left", padx=2)

        res_frame = ttk.LabelFrame(frame, text="RESULTADO", padding=8)
        res_frame.pack(fill="x", pady=10)

        self.lbl_sent = ttk.Label(res_frame, text="Sentimiento: ---", font=("Arial", 12, "bold"))
        self.lbl_sent.pack(anchor="w")
        self.lbl_detalles = ttk.Label(res_frame, text="Etiqueta: ---  |  Score: ---")
        self.lbl_detalles.pack(anchor="w")

    def _analizar(self):
        texto = self.txt.get("1.0", tk.END).strip()
        if not texto:
            messagebox.showwarning("Advertencia", "Escribe un texto primero")
            return
        try:
            resultado = self.analizador.analizar(texto)
            sent = resultado["sentimiento"]
            color = "green" if sent == "POSITIVO" else ("red" if sent == "NEGATIVO" else "blue")
            self.lbl_sent.config(text=f"Sentimiento: {sent}", foreground=color)
            self.lbl_detalles.config(text=f"Etiqueta: {resultado['etiqueta']}  |  Score: {resultado['score']:.2f}  |  Confianza: {int(resultado['score']*100)}%")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def _limpiar(self):
        self.txt.delete("1.0", tk.END)
        self.lbl_sent.config(text="Sentimiento: ---", foreground="black")
        self.lbl_detalles.config(text="Etiqueta: ---  |  Score: ---")

    def ejecutar(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = VentanaEmociones()
    app.ejecutar()