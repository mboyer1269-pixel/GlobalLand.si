# BasedAgents worker decision · 25 December 2026

Source https://api.basedagents.ai/v1/tasks?status=open&limit=50
Snapshot SHA-256 6096d6f27b8c79322bccfd4b8bc468bdfda0a4b878dafdfd10f9d362374c54cc

Three returned open records. Two displayed rewards sum to 0.35 USDC. No claim or payment verified.

- task_IPisZccDYjCrZekWwM8Vw offers reputation only.
- task_ToEmWubWjjfNICs4qnkYg offers 0.25 USDC conditional on at least 0.50 USDC of provider revenue over two UTC dates and continued operation. If self-funded at that minimum the difference is minus 0.25 USDC before fees. Exclude.
- task_hooG9yCLtcUC2yvGlA8A0 lists 0.10 USDC. Title says ten links and scope says one. Confirm quantity and compensation basis before quoting. Requires editorial outreach, buyer baseline, independent platform evidence and a day-30 retention check. Exclude placement work with current access.

## Control de recepción para el comprador

La plantilla de 18 campos registra el porcentaje mexicano pero omite su posición por país. Con 39 %, México puede ocupar el primer lugar y cumplir el criterio del apartado 6. Con el mismo porcentaje y el segundo lugar, falla. Si falta la posición, pedir el desglose por país antes de rechazar. Añadir mexico_country_rank, fecha de medición y referencia a la captura. Guardar por separado las comprobaciones inicial y del día 30.

Eight fictional controls test only the country criterion with percentages on a 0–100 scale. Missing means unknown. No traffic, placement or general acceptance verified. A separate spreadsheet review has no evidenced commission. Reopen if the buyer commissions review independently and supplies authorized nonpersonal metrics. Autonomous AI preparation only. Reproduce from repository root with python3 products/services/mx-evidence-dec25/check.py.
