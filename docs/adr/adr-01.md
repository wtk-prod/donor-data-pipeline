# ADR 1 : colonnes des exports fictifs issues des formulaires publics

## Contexte

N'ayant pas accès aux exports réels d'Amnesty International Belgique
francophone, je me sers de ses formulaires de don comme base pour déterminer
quelles sont les données dont elle dispose sur ses donateurs. Par souci de
crédibilité, il est nécessaire de déterminer quels champs sont obligatoires
et sous quelle forme ils doivent être remplis.

Cependant, les formulaires ne l'indiquent pas tous de la même façon :

- le formulaire de don (rGive) le précise pour chaque champ dans sa
  configuration ;
- les formulaires de pétition et de newsletter (SPIP, le logiciel du site)
  utilisent trois marques d'obligation :
  1. un astérisque dans le libellé ;
  2. l'attribut HTML `required` ;
  3. la classe `obligatoire` sur le bloc du champ.

Deux limites :

- ces marques ne concordent pas toujours (par exemple, la question de la
  pétition sur l'envoi d'informations ne porte que la classe
  `obligatoire`) ;
- seul le serveur applique la règle finale (non consultable).

## Décision

Utilisation des trois formulaires publics comme source : don, pétition et
newsletter.

Création d'une colonne par champ que la personne remplit, nommée d'après le nom
technique du champ. Pour le don, le type de don et le montant deviennent
aussi des colonnes.

Gestion des champs: obligatoire s'ils portent au moins une des trois
marques SPIP, ou la valeur `required` dans la configuration de rGive.


## Statut

Acceptée.

## Conséquences

- Chaque colonne se justifie par une ligne de `docs/releve_formulaires.md`.
- Le format réel des exports reste une hypothèse : noms des colonnes,
  formats de date, identifiants, montants.
- Un champ que seul le serveur exige peut être noté facultatif, et un
  champ marqué obligatoire peut être accepté vide par le serveur.
- Si les formulaires changent, il faut refaire le relevé. Un nouvel ADR
  remplacera alors celui-ci, qui restera dans le dépôt.