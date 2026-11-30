# -*- coding: utf-8 -*-
"""Datos estructurados. Solo lo que es cierto hoy: ni precios, ni valoraciones,
   ni funciones que la web no afirma en el texto visible."""
from base import *

INLANG = {'es': 'es-ES', 'en': 'en', 'pt': 'pt-PT'}


def breadcrumb(items):
    """items: [(nombre, url), …] empezando por Inicio."""
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": D + u}
        for i, (n, u) in enumerate(items)]}


def service(nombre, desc, url, tipo='Software de cata'):
    return {"@type": "Service", "name": nombre, "serviceType": tipo, "description": desc,
            "url": D + url, "provider": {"@id": D + "/#org"},
            "areaServed": [{"@type": "Country", "name": "España"}, {"@type": "Country", "name": "Portugal"}]}


def org():
    return {"@type": "Organization", "@id": D + "/#org", "name": "Cataris", "url": D + "/",
            "logo": D + "/img/og.jpg",
            "description": "Software profesional de cata: soluciones para catar, puntuar, evaluar y "
                           "clasificar productos en concursos, escuelas, bodegas, paneles de AOVE y catas privadas.",
            "email": MAIL, "telephone": TELR,
            "address": {"@type": "PostalAddress", "addressLocality": "Sevilla",
                        "addressRegion": "Andalucía", "addressCountry": "ES"},
            "knowsAbout": ["Concursos de cata", "Ficha de cata", "Análisis sensorial", "Escuelas de cata",
                           "Aceite de oliva virgen extra", "Vino", "Espirituosos"]}


def sw(lang='es'):
    desc = {
        'es': "Aplicación de cata para móvil, tablet y ordenador: ficha configurable, evaluación y "
              "puntuación digital, registro de notas de cata, histórico y perfil organoléptico.",
        'en': "Tasting app for phone, tablet and computer: configurable tasting sheet, digital scoring, "
              "tasting notes, history and sensory profile.",
        'pt': "Aplicação de prova para telemóvel, tablet e computador: ficha configurável, pontuação "
              "digital, notas de prova, histórico e perfil sensorial.",
    }[lang]
    return {"@type": "SoftwareApplication", "@id": D + "/#software", "name": "Cataris",
            "applicationCategory": "BusinessApplication",
            "operatingSystem": "Navegador web: iOS, Android, Windows, macOS",
            "url": D + "/", "inLanguage": INLANG[lang], "publisher": {"@id": D + "/#org"},
            "description": desc}


def web(url, titulo, desc, crumbs=None, lang='es'):
    w = {"@type": "WebPage", "@id": D + url + "#page", "url": D + url, "name": titulo,
         "description": desc, "inLanguage": INLANG[lang], "publisher": {"@id": D + "/#org"}}
    if crumbs:
        w["breadcrumb"] = breadcrumb(crumbs)
    return w


def article(url, titulo, desc, img, publicado, crumbs):
    return [{"@type": "Article", "@id": D + url + "#article", "headline": titulo, "description": desc,
             "image": D + img, "datePublished": publicado, "dateModified": publicado,
             "inLanguage": "es-ES", "mainEntityOfPage": D + url,
             "author": {"@id": D + "/#org"}, "publisher": {"@id": D + "/#org"}},
            breadcrumb(crumbs)]


def grafo(*bloques):
    plano = []
    for b in bloques:
        if isinstance(b, list):
            plano.extend(b)
        elif b:
            plano.append(b)
    return {"@context": "https://schema.org", "@graph": plano}
