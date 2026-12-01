"""Servidor MCP de requisitos (solo lectura).

Laboratorio 16 - Tópicos Especiales II
Einar Delgado (7-714-1457)
"""
from mcp.server import MCPServer

mcp = MCPServer("RequisitosLab")


@mcp.tool()
def requisito_prioridad() -> str:
    """Devuelve el requisito autorizado para tareas."""
    return (
        "Agregar prioridad alta, media o baja; por defecto media. "
        "Rechazar otra prioridad con ValueError. "
        "Crear filtrar_por_prioridad(tareas, prioridad). "
        "Conservar agregar(tareas, titulo) y pendientes(tareas). "
        "Agregar pruebas válidas, inválidas y de regresión."
    )
