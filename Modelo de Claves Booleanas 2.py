import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

stop_words = set(stopwords.words('spanish'))

def proceso_t_m_s(texto):
    tokens = word_tokenize(texto.lower())
    return set([word for word in tokens if word.isalnum() and word not in stop_words])

def busqueda_booleana(query):
    terms = query.split()
    result_set = set(documentos.keys())
        
    i = 0
    while i < len(terms):
        term = terms[i]
        if term == "AND":
            i += 1
            result_set &= index.get(terms[i], set())  # Intersección (AND)
        elif term == "OR":
            i += 1
            result_set |= index.get(terms[i], set())  # Unión (OR)
        elif term == "NOT":
            i += 1
            result_set -= index.get(terms[i], set())  # Diferencia (NOT)
        else:
            result_set &= index.get(term, set())  # Primera palabra
        i += 1
    return result_set



documentos ={"doc1": "Los egipcios construyeron las pirámides y desarrollaron una escritura jeroglífica.",
             "doc2": "La civilización romana fue una de las más influyentes en la historia occidental.",
             "doc3": "Los mayas eran expertos astrónomos y tenían un avanzado sistema de escritura.",
             "doc4": "La antigua Grecia sentó las bases de la democracia y la filosofía moderna.",
             "doc5": "Los sumerios inventaron la escritura cuneiforme y fundaron las primeras ciudades."
             }


index = {}
for doc_id, text in documentos.items():
    words = proceso_t_m_s(text)
    for word in words:
        if word not in index:
            index[word] = set()
        index[word].add(doc_id)

Bandera = True

print("¿Qué tipo de consulta quiere realizar?")
print("¿quiere dos juntos (AND), separados (OR) o excluir uno (NOT)?")

while Bandera:
    print("---TIPOS DE CONSULTA---")
    print("1:AND")
    print("2:OR")
    print("3:NOT")
    print("salir: termina el programa")
    tipo_consulta = input("Ingrese el numero de la consulta que quiere (si quiere finalizar ingrese 'salir'):").lower()


    if tipo_consulta == "1":
        palabra1 = input("Ingrese la primera palabra: ").lower()
        palabra2 = input("Ingrese la segunda palabra: ").lower()
        consulta = f"{palabra1} AND {palabra2}"
        print(f"resultados para la consulta '{consulta}':")
        print(busqueda_booleana(consulta))
    
    if tipo_consulta == "2":
        palabra1 = input("Ingrese la primera palabra: ").lower()
        palabra2 = input("Ingrese la segunda palabra: ").lower()
        consulta = f"{palabra1} OR {palabra2}"
        print(f"resultados para la consulta '{consulta}':")
        print(busqueda_booleana(consulta))
    
    if tipo_consulta == "3":
        palabra1 = input("Ingrese la primera palabra: ").lower()
        palabra2 = input("Ingrese la segunda palabra: ").lower()
        consulta = f"{palabra1} NOT {palabra2}"
        print(f"resultados para la consulta '{consulta}':")
        print(busqueda_booleana(consulta))
    
    if tipo_consulta == "salir":
        Bandera = False
    
    if tipo_consulta not in ["1", "2", "3", "salir"]:
        print("Ingrese un numero valido")