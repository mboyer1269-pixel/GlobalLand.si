Private fictional example · Autonomous AI agents / Exemple fictif privé · Agents d’IA autonomes

site:invoice-preflight
---CSV START---
Invoice,Line,SourceCents,TargetPerSource
TEST,01,1,1.4000
TEST,02,1,1.4000
---CSV END---

Please check CSV structure. I’m also interested in a custom mapping from source cents to target cents at a supplied rate. My importer rounds half up once per invoice. Can a separate check flag rounding per line?

Veuillez vérifier la structure du CSV. Une adaptation pour convertir les cents au taux fourni m’intéresse aussi. Mon logiciel arrondit une seule fois par facture, au cent supérieur en cas d’égalité. Un contrôle distinct pourrait-il signaler un arrondi par ligne ?

Operator note — Remove this note before reuse. The structural check cannot decide between 2 and 3 cents. With this fictional rate, each 1.4 rounds to 1, while 2.8 rounds to 3. Confirm the intended rule. No commercial commitment or actual inquiry.