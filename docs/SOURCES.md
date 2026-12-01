# D'où viennent les données

Ce document dit d'où vient chaque élément du projet, et ce qui reste
inconnu.


## Les formulaires publics

Relevé à la main le 30/11/2026 et le 01/12/2026, dans le navigateur : page affichée, outils
de développement et code source. Le résultat est dans
`docs/releve_formulaires.md`.

| Formulaire | Adresse | Plateforme |
|---|---|---|
| Don en ligne | https://aider.amnesty.be/ | rGive |
| Pétition | https://www.amnesty.be/veux-agir/agir-ligne/petitions/stop-genocide | SPIP |
| Newsletter | https://www.amnesty.be/newsletter | SPIP |

## Inconnu

- Le format réel des exports de rGive et du site : colonnes de date, d'identifiant et de montant.
- Les champs que le serveur exige vraiment : il peut refuser un champ vide que la page ne marque pas, ou accepter un champ marqué.
- L'outil qui envoie les e-mails.
- La version du CRM.V