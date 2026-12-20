from datetime import date, datetime
import math

NULOS = {"", "n/a", "na", "null", "none", "-", "?", "nan"}
PAISES = {"ES", "FR", "PT", "IT", "AL", "BE", "UK"}
FORMATOS = ["%Y-%m-%d", "%d/%m/%Y", "%d-%m-%y"]


def limpiar_numero(texto):
  if texto is None or not str(texto).strip():
    return None
  t = str(texto).replace("€", "").replace("EUR", "").strip().lower()
  if t in NULOS:
    return None
  if "," in t:
    t = t.replace(".", "").replace(",", ".")
  try:
    valor = float(t)
  except ValueError:
    return None
  return valor if math.isfinite(valor) else None


def limpiar_texto(texto):
  if texto is None or not str(texto).strip():
    return None
  t = " ".join(str(texto).strip().split())
  if not t or t.lower() in NULOS:
    return None
  return t.title()


def parsear_fecha_y_formato(texto):
  if texto is None:
    return None, None
  t = str(texto).strip()
  if not t:
    return None, None
  for formato in FORMATOS:
    try:
      return datetime.strptime(t, formato).date(), formato
    except ValueError:
      pass
  return None, None


def parsear_fecha(texto):
  fecha, _ = parsear_fecha_y_formato(texto)
  return fecha


def parsear_decimal(texto):
  n = limpiar_numero(texto)
  return float(n) if n is not None else None


def parsear_entero(texto):
  n = limpiar_numero(texto)
  if n is None or not n.is_integer():
    return None
  return int(n)


def limpiar_cantidad(texto):
  cantidad = parsear_entero(texto)
  return cantidad if cantidad is not None and cantidad > 0 else None


def limpiar_fecha(texto):
  return parsear_fecha_y_formato(texto)[0]
import importlib
import utils
# Una vez terminado, descomenta la línea y guarda en utils.py

from datetime import date, datetime
from utils import limpiar_numero

## TODO: abre el fichero ventas_dirty.csv con un editor de texto y mira si te falta algún formato de fecha y ponlo en la lista de FORMATOS
FORMATOS = ["%Y-%m-%d", "%d/%m/%Y", "%d-%m-%y"]


def parsear_fecha_y_formato(texto):
  """Devuelve (date, formato) o (None, None)."""
  if texto is None:
    return None, None
  t = str(texto).strip()
  if not t:
    return None, None

  for formato in FORMATOS:
    try:
      return datetime.strptime(t, formato).date(), formato
    except ValueError:
      pass
  return None, None


def parsear_fecha(texto):
  """Devuelve un objeto date o None."""
  fecha, _ = parsear_fecha_y_formato(texto)
  return fecha


def parsear_decimal(texto):
  n = limpiar_numero(texto)
  return float(n) if n is not None else None


def parsear_entero(texto):
  n = limpiar_numero(texto)
  if n is None or not n.is_integer():
    return None
  return int(n)


def limpiar_cantidad(texto):
  cantidad = parsear_entero(texto)
  return cantidad if cantidad is not None and cantidad > 0 else None


def limpiar_fecha(texto):
  return parsear_fecha_y_formato(texto)[0]  # solamente devuelve el primer elemento
import importlib
import utils
# Una vez terminado, descomenta la línea y guarda en utils.py

from datetime import date, datetime
from utils import limpiar_numero

## TODO: abre el fichero ventas_dirty.csv con un editor de texto y mira si te falta algún formato de fecha y ponlo en la lista de FORMATOS
FORMATOS = ["%Y-%m-%d", "%d/%m/%Y", "%d-%m-%y"]


def parsear_fecha_y_formato(texto):
  """Devuelve (date, formato) o (None, None)."""
  if texto is None:
    return None, None
  t = str(texto).strip()
  if not t:
    return None, None

  for formato in FORMATOS:
    try:
      return datetime.strptime(t, formato).date(), formato
    except ValueError:
      pass
  return None, None


def parsear_fecha(texto):
  """Devuelve un objeto date o None."""
  fecha, _ = parsear_fecha_y_formato(texto)
  return fecha


def parsear_decimal(texto):
  n = limpiar_numero(texto)
  return float(n) if n is not None else None


def parsear_entero(texto):
  n = limpiar_numero(texto)
  if n is None or not n.is_integer():
    return None
  return int(n)


def limpiar_cantidad(texto):
  cantidad = parsear_entero(texto)
  return cantidad if cantidad is not None and cantidad > 0 else None


def limpiar_fecha(texto):
  return parsear_fecha_y_formato(texto)[0]  # solamente devuelve el primer elemento
import importlib
import utils
# Una vez terminado, descomenta la línea y guarda en utils.py

from datetime import date, datetime
from utils import limpiar_numero

## TODO: abre el fichero ventas_dirty.csv con un editor de texto y mira si te falta algún formato de fecha y ponlo en la lista de FORMATOS
FORMATOS = ["%Y-%m-%d", "%d/%m/%Y", "%d-%m-%y"]


def parsear_fecha_y_formato(texto):
  """Devuelve (date, formato) o (None, None)."""
  if texto is None:
    return None, None
  t = str(texto).strip()
  if not t:
    return None, None

  for formato in FORMATOS:
    try:
      return datetime.strptime(t, formato).date(), formato
    except ValueError:
      pass
  return None, None


def parsear_fecha(texto):
  """Devuelve un objeto date o None."""
  fecha, _ = parsear_fecha_y_formato(texto)
  return fecha


def parsear_decimal(texto):
  n = limpiar_numero(texto)
  return float(n) if n is not None else None


def parsear_entero(texto):
  n = limpiar_numero(texto)
  if n is None or not n.is_integer():
    return None
  return int(n)


def limpiar_cantidad(texto):
  cantidad = parsear_entero(texto)
  return cantidad if cantidad is not None and cantidad > 0 else None


def limpiar_fecha(texto):
  return parsear_fecha_y_formato(texto)[0]  # solamente devuelve el primer elemento
