"""Orquestador de tres agentes (Planificador, Implementador, Revisor) + Documentador (reto).

Laboratorio 16 - Tópicos Especiales II
Einar Delgado (7-714-1457)

Los agentes solo PROPONEN texto en evidencias/. No escriben en el repositorio,
no ejecutan comandos generados por el modelo y no hacen commits ni merge.
"""
import asyncio
import subprocess
import sys
from pathlib import Path

from mcp import Client
from mcp.types import TextContent
from mcp_requisitos import mcp
from ollama import chat

MODELO = "qwen2.5-coder:3b"
EVID = Path("evidencias")
EVID.mkdir(exist_ok=True)


async def leer_requisito():
    async with Client(mcp) as cliente:
        resultado = await cliente.call_tool(
            "requisito_prioridad", {}
        )
        if resultado.is_error:
            raise RuntimeError("Falló la herramienta MCP")
        return "\n".join(
            x.text for x in resultado.content
            if isinstance(x, TextContent)
        )


def consultar(rol, instruccion, datos):
    respuesta = chat(
        model=MODELO,
        messages=[
            {"role": "system", "content": instruccion},
            {"role": "user", "content": datos},
        ],
    )
    return respuesta.message.content or ""


async def proponer():
    req = await leer_requisito()
    base = Path("tareas.py").read_text(encoding="utf-8")
    plan = consultar(
        "planificador",
        "Eres planificador. Define pasos, criterios y pruebas. "
        "No escribas código ni inventes requisitos. "
        "Responde SOLO en texto con tres secciones numeradas: 1) Contrato de API "
        "(firmas de funciones), 2) Criterios de aceptación verificables, 3) Lista de "
        "pruebas unitarias a escribir (nombre y qué verifica). Prohibido incluir bloques de código.",
        "REQUISITO MCP:\n" + req + "\nCÓDIGO:\n" + base,
    )
    (EVID / "01_plan.md").write_text(plan, encoding="utf-8")
    propuesta = consultar(
        "implementador",
        "Eres implementador. Propón tareas.py y tests completos. "
        "Conserva API antigua; no uses paquetes externos. "
        "Entrega exactamente dos bloques de código Python: el primero es tareas.py "
        "(solo funciones, sin código ejecutable a nivel de módulo) y el segundo es "
        "tests/test_tareas.py usando unittest, que conserve test_agregar y test_titulo_vacio.",
        "REQUISITO:\n" + req + "\nPLAN:\n" + plan
        + "\nCÓDIGO ACTUAL:\n" + base,
    )
    (EVID / "02_propuesta.md").write_text(
        propuesta, encoding="utf-8"
    )
    print("Revise 01_plan.md y 02_propuesta.md.")


async def revisar():
    req = await leer_requisito()
    pruebas = subprocess.run(
        [sys.executable, "-m", "unittest", "discover",
         "-s", "tests", "-v"],
        capture_output=True, text=True, timeout=30,
    )
    evidencia = ("REQUISITO:\n" + req
                 + "\nCÓDIGO:\n" + Path("tareas.py").read_text(encoding="utf-8")
                 + "\nTESTS:\n" + Path("tests/test_tareas.py").read_text(encoding="utf-8")
                 + "\nRESULTADO:\n" + pruebas.stdout + pruebas.stderr)
    informe = consultar(
        "revisor",
        "Evalúa requisito, seguridad y pruebas. Señala faltantes; "
        "no afirmes que todo pasa si no hay evidencia.",
        evidencia,
    )
    (EVID / "03_revision.md").write_text(
        informe, encoding="utf-8"
    )
    print("Exit code pruebas:", pruebas.returncode)
    print("Revise evidencias/03_revision.md")


async def documentar():
    """Reto (paso 32): cuarto agente que SUGIERE un README; no escribe el README del proyecto."""
    plan = (EVID / "01_plan.md").read_text(encoding="utf-8")
    codigo = Path("tareas.py").read_text(encoding="utf-8")
    sugerencia = consultar(
        "documentador",
        "Eres documentador técnico. Redacta en español un README.md breve para este módulo: "
        "propósito, funciones públicas con ejemplos de uso y cómo ejecutar las pruebas "
        "(python -m unittest discover -s tests -v). Describe solo lo que existe en el código; "
        "no inventes funciones, dependencias ni comandos de despliegue.",
        "PLAN APROBADO:\n" + plan + "\nCÓDIGO APROBADO:\n" + codigo,
    )
    (EVID / "04_readme_sugerido.md").write_text(sugerencia, encoding="utf-8")
    print("Revise evidencias/04_readme_sugerido.md (no se escribió README.md).")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    modo = input("Modo (proponer/revisar/documentar): ").strip()
    if modo == "revisar":
        asyncio.run(revisar())
    elif modo == "documentar":
        asyncio.run(documentar())
    else:
        asyncio.run(proponer())
