---
name: azure-devops-sprint-testcases
description: >-
  Lista User Stories de un sprint y equipo en Azure DevOps, redacta casos de prueba manuales en español a partir del título, descripción y criterios de aceptación de cada historia, y crea work items Test Case vinculados con Tested By mediante el MCP user-ado. Usar cuando el usuario pida generar test cases desde un sprint, historias de usuario en ADO, vínculo Tested By, o automatizar QA sobre Azure DevOps sin ejecutar el script Python.
---

# Test cases desde sprint (Azure DevOps + MCP)

## Cuándo usar este skill

El usuario indica **proyecto**, **equipo** y **sprint** (número o nombre), y quiere **casos de prueba** en ADO asociados a cada **User Story** con relación **Tested By**.

Antes de llamar herramientas MCP, **leer el descriptor** de cada tool en el filesystem del MCP (`mcps/user-ado/tools/*.json`) para parámetros exactos.

## Herramientas MCP (servidor user-ado)

1. **`work_list_iterations`** — `project`, opcional `depth` (p. ej. `3` si el árbol es profundo). Devuelve la jerarquía de iteraciones por equipo. Cada sprint tiene:
   - **`path`**: p. ej. `\Desarrollo\Iteration\Core\Sprint 22` (incluye **equipo** y nombre del sprint).
   - **`identifier`**: GUID a usar como **`iterationId`** en el paso siguiente (no confundir con el `id` numérico del nodo).
   Si hay varios equipos con el mismo nombre de sprint, elegir el nodo cuyo `path` coincida con el **equipo** pedido. Si hay ambigüedad, listar candidatos y pedir confirmación.
2. **`wit_get_work_items_for_iteration`** — `project`, **`iterationId`** (GUID del paso 1), **`team`** (nombre del equipo, p. ej. `Core`). La respuesta es **`workItemRelations`**: un grafo de vínculos (padre/hijo), no una lista plana de tipos.
3. **Obtener User Stories del sprint (patrón recomendado)**  
   - Recolectar **todos los IDs únicos** apareciendo en `target.id` y `source.id` de cada elemento de `workItemRelations` (el sprint incluye US, tareas, bugs, etc.).  
   - Llamar **`wit_get_work_items_batch_by_ids`** — `project`, `ids` (array numérico; respetar límites del API, trocear en lotes si hace falta), opcional `fields`: `System.Id`, `System.WorkItemType`, `System.Title`, `System.State`.  
   - **Filtrar** en el resultado los ítems con `System.WorkItemType == "User Story"`. Esa es la lista de historias del sprint para el equipo.
4. **`wit_get_work_item`** — `project`, `id`, `expand` según haga falta. Usar **por cada US** cuando haga falta redactar casos: título, descripción HTML, criterios de aceptación. Convertir HTML a texto claro para razonar (sin inventar reglas fuera del texto).
5. **`testplan_create_test_case`** — Crear cada Test Case:
   - `project`, `title`
   - `steps`: formato obligatorio del tool — cada línea `N. Acción|Resultado esperado` (sin el carácter `|` dentro del texto de acción o resultado).
   - **`testsWorkItemId`**: id numérico de la **User Story** para el vínculo **Tested By** (según el descriptor del MCP).
6. Si la creación no vinculara bien, **`wit_work_items_link`** con tipo coherente con "tested by" / documentación ADO.

## Flujo paso a paso

1. Confirmar **organización/proyecto** si el usuario fue vago; reutilizar contexto previo cuando exista.
2. **`work_list_iterations`** → localizar el nodo cuyo `path` coincida con el equipo y el sprint (ej.: `\Desarrollo\Iteration\Core\Sprint 22`) y copiar su **`identifier`** (GUID) como **`iterationId`**.
3. **`wit_get_work_items_for_iteration`** con `team` = equipo → de **`workItemRelations`**, unir IDs de `source` y `target` → **`wit_get_work_items_batch_by_ids`** → quedarse solo con **`User Story`**.
4. Por cada historia (o por las que el usuario elija):
   - Leer detalle de la US.
   - Redactar **varios** Test Cases en español que cubran descripción y criterios; incluir negativos solo si están fundados en el texto.
   - Crear cada caso con `testplan_create_test_case` y `testsWorkItemId` = id de esa US.
5. Resumir al usuario: ids de Test Case creados y US asociadas; sugerir verificación en ADO (relación Tested By).

## Calidad y límites

- No inventar reglas de negocio no mencionadas en la US.
- Si el volumen es muy grande, proponer procesar por **lotes** o priorizar historias y pedir confirmación.
- Si falta permiso o falla la API, reportar el error y el work item afectado.

## Relación con el repo (script opcional)

En este repositorio existe **`ado_qa_app`** (CLI Python) para el mismo fin vía REST: útil en **terminal**, **CI** o modo **Cursor** exportando `cursor_test_prompts.md`. Este skill **no requiere** ejecutar ese script si el usuario trabaja solo con MCP en el chat.
