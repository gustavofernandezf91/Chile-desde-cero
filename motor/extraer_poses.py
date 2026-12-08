"""Separa cada pose de una hoja de personaje sobre verde croma.

Uso:
    python3 motor/extraer_poses.py HOJA.png CARPETA_SALIDA [--prefijo PER-001]

Entrega un PNG con transparencia por pose, recortado con margen, y un
reporte con el tamaño de cada una. Calibra el verde con las esquinas de la
hoja, porque ChatGPT no entrega siempre el mismo tono de verde.
"""
import argparse
import json
import os

import numpy as np
from PIL import Image
from scipy import ndimage


def mascara_verde(rgb, ref):
    r, g, b = [rgb[..., i].astype(np.int16) for i in range(3)]
    # distancia al verde de referencia y dominancia del canal verde
    d = np.sqrt(((rgb.astype(np.int32) - ref) ** 2).sum(-1))
    dominante = (g - np.maximum(r, b)) > 60
    return (d < 95) | dominante


def despill(rgba):
    """Quita el halo verde de los bordes: el verde no puede superar al mayor de rojo y azul."""
    r, g, b, a = [rgba[..., i].astype(np.int16) for i in range(4)]
    tope = np.maximum(r, b)
    borde = (a > 0) & (a < 255) | (g > tope + 20)
    g = np.where(borde, np.minimum(g, tope + 10), g)
    rgba[..., 1] = np.clip(g, 0, 255).astype(np.uint8)
    return rgba


def extraer(ruta, salida, prefijo, area_min=0.01, margen=12):
    im = np.array(Image.open(ruta).convert('RGB'))
    h, w, _ = im.shape
    esquinas = np.concatenate([im[:8, :8].reshape(-1, 3), im[:8, -8:].reshape(-1, 3),
                               im[-8:, :8].reshape(-1, 3), im[-8:, -8:].reshape(-1, 3)])
    ref = np.median(esquinas, axis=0).astype(np.int16)
    fondo = mascara_verde(im, ref)
    figura = ~fondo
    figura = ndimage.binary_opening(figura, iterations=2)
    # piezas grandes = cuerpos; piezas chicas (marcas de sorpresa, objetos sueltos)
    # se asignan al cuerpo más cercano
    etiquetas, n = ndimage.label(ndimage.binary_dilation(figura, iterations=3))
    areas = ndimage.sum(figura, etiquetas, range(1, n + 1))
    grandes = [i + 1 for i, a in enumerate(areas) if a >= area_min * h * w]
    if grandes:
        dist, (iy, ix) = ndimage.distance_transform_edt(~np.isin(etiquetas, grandes), return_indices=True)
        cercano = etiquetas[iy, ix]
        etiquetas = np.where(etiquetas > 0, cercano, 0)
    os.makedirs(salida, exist_ok=True)
    poses = []
    for i in grandes:
        ys, xs = ndimage.find_objects((etiquetas == i).astype(int))[0]
        y0, y1 = max(ys.start - margen, 0), min(ys.stop + margen, h)
        x0, x1 = max(xs.start - margen, 0), min(xs.stop + margen, w)
        alfa = (figura & (etiquetas == i))[y0:y1, x0:x1]
        alfa = ndimage.gaussian_filter(alfa.astype(float), 0.8)
        rgba = np.dstack([im[y0:y1, x0:x1], (alfa * 255).astype(np.uint8)])
        rgba = despill(rgba)
        poses.append((y0, x0, rgba))
    # orden de lectura: filas de arriba abajo, luego izquierda a derecha
    poses.sort(key=lambda p: (round(p[0] / (h * 0.25)), p[1]))
    reporte = []
    for k, (y0, x0, rgba) in enumerate(poses, 1):
        nombre = f'{prefijo}_pose{k:02d}.png'
        Image.fromarray(rgba, 'RGBA').save(os.path.join(salida, nombre))
        reporte.append({'archivo': nombre, 'ancho': int(rgba.shape[1]), 'alto': int(rgba.shape[0])})
    with open(os.path.join(salida, f'{prefijo}_reporte.json'), 'w') as f:
        json.dump({'hoja': os.path.basename(ruta), 'verde_referencia': ref.tolist(), 'poses': reporte}, f, indent=2)
    return reporte


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('hoja')
    ap.add_argument('salida')
    ap.add_argument('--prefijo', default='PER')
    a = ap.parse_args()
    r = extraer(a.hoja, a.salida, a.prefijo)
    print(f'{len(r)} poses extraídas')
