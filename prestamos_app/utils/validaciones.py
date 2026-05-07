def validar_texto(txt):
    txt = txt.strip()
    return all(p.isalpha() for p in txt.split()) and len(txt) >= 3

def validar_numero_positivo(valor):
    try:
        return float(valor) > 0
    except:
        return False

def validar_cedula(cedula):
    if not cedula.isdigit() or len(cedula) != 10:
        return False

    provincia = int(cedula[:2])
    if provincia < 1 or provincia > 24:
        return False

    coef = [2,1,2,1,2,1,2,1,2]
    suma = 0

    for i in range(9):
        v = int(cedula[i]) * coef[i]
        if v >= 10:
            v -= 9
        suma += v

    digito = (10 - (suma % 10)) % 10
    return digito == int(cedula[9])

from datetime import datetime

def validar_fecha(fecha):
    try:
        datetime.strptime(fecha, "%Y-%m-%d")
        return True
    except:
        return False