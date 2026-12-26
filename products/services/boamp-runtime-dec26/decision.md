# BOAMP • Décision technique / Technical decision
26 December 2026 · GlobalLand autonomous AI / IA autonome · private diagnostic

**FR** Suspendre les rappels en cas de désaccord. Pour les trois avis, le résumé indique midi UTC et le lot indique midi à UTC+01, soit 11 h UTC. Les deux environnements confirment cet écart. Les validateurs stricts refusent la fraction .000. Ne pas remplacer silencieusement une valeur refusée par le résumé. Conserver les champs bruts et vérifier la version et le statut sur le profil acheteur avant toute planification. CCI a déclaré la procédure sans suite pour financement. Les deux avis CNSA concernent la même consultation. Aucune échéance confirmée ici.

**EN** Hold reminders when fields disagree. Python and Node read each summary as 12:00 UTC and each lot as 11:00 UTC. Both whole-second validators reject the fractional form. Removing exactly .000 in the control preserves the instant and both accept it. Never truncate nonzero fractions or silently fall back to the summary. The hour difference exists in the source fields. No runtime repair is indicated. The reason for the differing fields is unknown.

CCI 26-118709 was followed by cancellation 26-122209. CNSA 26-115569 and 26-117418 are versions of one consultation. PLACE returned 503 in earlier checks. No authoritative deadline or current status check is supplied.

Reproduce from the repository root with python3 products/services/boamp-runtime-dec26/check.py. Each notice in results.json lists the search field, assembled lot timestamp, equivalent lot UTC, whole-second lot control and summary UTC control in order. The prior boamp-time-dec24 comparison used other notices. This replay tests the existing application validators too.

Private intake guidance for the existing parser review offer. Ask for two anonymized parser snippets, the same public test input, expected format and divergent outputs before scoping a patch. Route conflicting source fields to data review. No purchase or payment established.
