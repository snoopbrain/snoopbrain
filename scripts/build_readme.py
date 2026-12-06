import json
from pathlib import Path
from urllib.parse import quote


def format_links(project: dict) -> str:
    links = project.get("links")
    if links:
        return " · ".join(f"[{item['label']}]({item['url']})" for item in links)
    return f"*{project.get('status', 'Privado')}*"


def build_readme(data: dict) -> str:
    doi_encoded = quote(data["doi"], safe="")
    email_encoded = quote(data["email"], safe="")

    rows = []
    for project in data["projects"]:
        stack_md = " ".join(f"`{tech}`" for tech in project["stack"])
        rows.append(
            f"| **{project['axis']}** | **{project['name']}** | "
            f"{project['description']} | {stack_md} | {format_links(project)} |"
        )

    table = "\n".join(rows)

    return f"""# {data['author']}

**{data['headline']}**

{data['affiliation']}

[![DOI](https://img.shields.io/badge/DOI-{doi_encoded}-0A66C2?style=flat-square&logo=doi&logoColor=white)](https://doi.org/{data['doi']})
[![UNAL](https://img.shields.io/badge/UNAL-Medell%C3%ADn-1B5E20?style=flat-square)](https://minas.medellin.unal.edu.co/)
[![Email](https://img.shields.io/badge/Email-{email_encoded}-EA4335?style=flat-square&logo=gmail&logoColor=white)](mailto:{data['email']})

---

## Perfil Técnico y Enfoque de Investigación

Ingeniero de Sistemas e Informática (Universidad Nacional de Colombia, Sede Medellín) e investigador aplicado enfocado en la convergencia entre **gemelos digitales 3D (WebGL/Three.js), sistemas ciberfísicos, fusión multisensorial, analítica geoespacial e inteligencia artificial aplicada**. Coautor de artículo científico arbitrado en navegación autónoma (*Ship Science & Technology* — COTECMAR), diseño y despliego plataformas que conectan el modelado matemático y la normatividad industrial (RAMS EN 50126, IEEE 1012-2016) con arquitecturas web escalables en **Python, TypeScript, Next.js y Cloud**.

---

## Arquitectura del Stack Tecnológico

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)
![Next.js](https://img.shields.io/badge/Next.js-000000?style=for-the-badge&logo=nextdotjs&logoColor=white)
![Three.js](https://img.shields.io/badge/Three.js-000000?style=for-the-badge&logo=threedotjs&logoColor=white)
![React](https://img.shields.io/badge/React-61DAFB?style=for-the-badge&logo=react&logoColor=black)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-06B6D4?style=for-the-badge&logo=tailwindcss&logoColor=white)
![Firebase](https://img.shields.io/badge/Firebase-DD2C00?style=for-the-badge&logo=firebase&logoColor=white)
![Vercel](https://img.shields.io/badge/Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white)

```text
+-------------------------------------------------------------------------+
|                    CAPA DE PRESENTACIÓN 3D                              |
|   Next.js (App Router) · TypeScript · Three.js / R3F · Tailwind CSS     |
+------------------------------------+------------------------------------+
                                     | REST / APIs / Eventos
+------------------------------------v------------------------------------+
|                 CAPA DE LÓGICA E IA                                     |
|     Python · NumPy · Pygame · Filtro de Kalman · Gemini API             |
+------------------------------------+------------------------------------+
                                     | Hosting / Datos / Despliegue
+------------------------------------v------------------------------------+
|                       CAPA CLOUD                                        |
|             Vercel · Firebase Hosting · GitHub Actions                  |
+-------------------------------------------------------------------------+
```

---

## Ecosistema de Proyectos y Publicaciones

| Eje | Proyecto / Publicación | Descripción Técnica | Stack Principal | Enlace / Publicación |
| :--- | :--- | :--- | :--- | :--- |
{table}

---

## Producción Científica y Reconocimientos

- **Artículo Científico Arbitrado:** *"Real-Time Obstacle Avoidance System for Autonomous Vessels Using Sensor Fusion"* (autoría propia junto a docente de la UNAL Sede Medellín), publicado en *Revista Ship Science & Technology* (COTECMAR) — [`DOI: {data['doi']}`](https://doi.org/{data['doi']}).
- **Ponencias:** CIDIN / Colombiamar 2025 y VII Encuentro Internacional PREXIA-UNAL 2026.

---

> **Propiedad Intelectual y Acceso al Código:** El código fuente comercial e institucional se mantiene en repositorios privados. El acceso está disponible bajo solicitud al correo [{data['email']}](mailto:{data['email']}).
"""


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    data = json.loads((root / "projects.json").read_text(encoding="utf-8"))
    (root / "README.md").write_text(build_readme(data), encoding="utf-8")
