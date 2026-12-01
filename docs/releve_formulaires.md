# Relevé des formulaires publics

## Méthode

Relevé à la main, sans envoyer aucun formulaire :

1. Ouvrir chaque page dans le navigateur. Sur la pétition, cliquer dans le champ e-mail pour afficher les autres champs.
2. Noter le texte affiché de chaque champ et son astérisque éventuel.
3. Lire le code HTML avec les outils de développement du navigateur (F12) : nom technique, obligation et format de chaque champ. Écarter les champs cachés.
4. Pour le don, lire la config de rGive (Ctrl+U).

## Contenu

Pour chaque champ que la personne remplit : son nom technique, le libellé
affiché, le type, les marques qui le disent obligatoire, et les contraintes
de format visibles dans le code. La date du relevé et l'adresse des pages
sont dans `docs/SOURCES.md`.

Nom technique : le `name` envoyé au serveur. Sur la newsletter, 
où les `name` sont chiffrés à chaque
chargement, l'`id` du champ.

Marques sur les pages SPIP : `*` (astérisque dans le libellé), `required`
(attribut HTML), `obligatoire` (classe SPIP sur le bloc du champ). Pour
rGive : la valeur `display` de la configuration.

Contraintes : `maxlength` et `pattern` (attributs HTML ou clés de rGive),
liste d'options, valeur par défaut.

## Don en ligne (rGive)

La personne choisit d'abord le type de don, ponctuel (`one-off`) ou mensuel
(`regular`), puis un montant : un montant proposé, ou un montant libre de
1 € au moins.

| Type de don | Montants proposés |
|---|---|
| ponctuel | 40, 60, 100 et 200 € |
| mensuel | 9, 12, 15 et 35 € |

Elle remplit ensuite ses coordonnées (étape `step-2`) :

| Champ technique | Libellé | Type | Obligatoire | Marque | Contraintes |
|---|---|---|---|---|---|
| `is_company` | Je suis une personne morale | boolean | non | | |
| `company_name` | Raison sociale | singleline | non | | affiché si `is_company` |
| `be_legal_form` | Forme juridique Belge | dropdown | non | | liste : SA, SRL, SC, SComm, ASBL, SNC, Autre ; affiché si `is_company` |
| `be_company_number` | Numéro d'entreprise Belge | singleline | non | | `pattern` du numéro d'entreprise belge ; affiché si `is_company` |
| `email` | E-mail | email | oui | `display` | |
| `civility` | Civilité | dropdown | oui | `display` | liste : Mme, M, X |
| `lastname` | Nom | singleline | oui | `display` | |
| `firstname` | Prénom | singleline | oui | `display` | |
| `donator_address1` | Nom de rue/avenue | singleline | oui | `display` | |
| `donator_address22` | Numéro de maison/Immeuble | singleline | non | | |
| `zip` | Code postal | singleline | oui | `display` | |
| `donator_address3` | Boite postale | number | non | | |
| `city` | Ville | singleline | oui | `display` | |
| `country` | Pays | dropdown | oui | `display` | liste de pays, `BE` par défaut |
| `phone` | Téléphone | tel | non | | |
| `birthdate` | Date de naissance (jj/mm/aaaa) | birthdate | non | | `pattern` : `\d{2}/\d{2}/\d{4}` |
| `be_registration_number` | Numéro de registre Belge | singleline | non | | |
| `optin_all` | J'autorise Amnesty International à me communiquer des informations… | boolean | non | | valeur par défaut : `1` |



## Pétition (SPIP)

| Champ technique | Libellé | Type | Obligatoire | Marque | Contraintes |
|---|---|---|---|---|---|
| `email` | Email | text | oui | `*`, `required`, `obligatoire` | |
| `prenom` | Prénom | text | oui | `*`, `required`, `obligatoire` | |
| `nom` | Nom | text | oui | `*`, `required`, `obligatoire` | |
| `civilite` | Civilité | select | oui | `*`, `obligatoire` | liste : Mme, M., Autre |
| `mobile` | aucun (exemple affiché : +32123123123) | text | non | | |
| `date_naissance` | Date de naissance | text | oui | `*`, `obligatoire` | `maxlength` : 10 ; exemple affiché : JJ/MM/AAAA |
| `subscribe` | J'autorise Amnesty International Belgique francophone à me communiquer… | radio | oui | `obligatoire` | oui ou non |



## Newsletter (SPIP)

| Champ technique | Libellé | Type | Obligatoire | Marque | Contraintes |
|---|---|---|---|---|---|
| `civilite` | Civilité | select | oui | `*`, `obligatoire` | liste : Femme, Homme, Autre |
| `email` | Courriel | text | oui | `*`, `required`, `obligatoire` | |
| `prenom` | Prénom | text | oui | `*`, `required`, `obligatoire` | |
| `nom` | Nom de famille | text | oui | `*`, `required`, `obligatoire` | |
| `mobile` | Mobile (au format : +32 456 123 456) | text | non | | format indiqué dans le libellé |
| `code_postal` | Code Postal | text | non | | |
| `pays` | Pays | select | non | | liste de pays, Belgique par défaut |

`pays` : nom supposé d'après le libellé (`for="champ_pays"`) et le bloc
(`editer_pays`) ; l'`id` du champ est `champ_champ_pays`.