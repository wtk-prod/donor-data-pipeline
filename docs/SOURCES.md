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

## Les codes postaux

Liste « Codes Postaux Belges (localité) », téléchargée le
01/12/2026 sur le portail Open Data Wallonie-Bruxelles (ODWB), au format
CSV, sans modification. Elle est dans `reference/codes_postaux_be.csv`.

| Élément | Valeur |
|---|---|
| Adresse | https://www.odwb.be/explore/dataset/code-postaux-belge/ |
| Éditeur | Code Postal.be |
| Attribution | National Geographic Institute (NGI-IGN, ngi.be) |
| Licence | CC BY-NC 4.0 : usage non commercial, attribution obligatoire |
| Texte de la licence | https://creativecommons.org/licenses/by-nc/4.0/ |
| Dernière modification | 31/03/2026 |
| Lignes | 2 761 |

## Inconnu

- Le format réel des exports de rGive et du site : colonnes de date, d'identifiant et de montant.
- Les champs que le serveur exige vraiment : il peut refuser un champ vide que la page ne marque pas, ou accepter un champ marqué.
- L'outil qui envoie les e-mails.
- La version du CRM.
