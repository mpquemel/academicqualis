# Academic Qualis — Manuel de l'utilisateur

**Version 1.0.0** · Auteur : **Melhym Quemel** — <mpquemel@gmail.com> · [Page du projet](https://github.com/mpquemel/academicqualis)

## 1. Description

**Academic Qualis** (`academicqualis`) est un module complémentaire pour NVDA qui consulte, d'un seul raccourci, la strate **Qualis CAPES** d'une revue scientifique à partir de son **ISSN** copié dans le presse-papiers.

Avec un seul raccourci, vous pouvez :

- Entendre la strate la plus récente de la revue et la période d'évaluation (par exemple, `Qualis A4 (2021-2024), Arquivos Brasileiros de Oftalmologia`).
- Ouvrir un rapport d'historique comprenant toutes les périodes d'évaluation trouvées dans la base de données ainsi que tous les domaines d'évaluation de la revue.
- Travailler entièrement **hors ligne** : la base de données est intégrée au module complémentaire ; aucun accès réseau n'est effectué et aucune donnée n'est envoyée où que ce soit.

Ce module complémentaire s'adresse aux chercheurs, étudiants, éditeurs et évaluateurs qui ont besoin de connaître la strate Qualis lors de la lecture d'un article, de la rédaction d'un texte ou de la comparaison de revues candidates.

## 2. Configuration requise

- **NVDA 2026.1 ou version ultérieure** (Python 3.13, 64-bit).
- **Windows 10 ou version ultérieure**.
- **Aucune connexion Internet requise** — la base de données est locale et en lecture seule.

## 3. Installation

1. Téléchargez le paquet `academicqualis-1.0.0.nvda-addon`.
2. Ouvrez directement le fichier, ou allez dans **Menu NVDA → Outils → Boutique de modules complémentaires → Installer depuis une source externe** et sélectionnez le fichier téléchargé.
3. Confirmez la demande d'installation et redémarrez NVDA lorsque cela vous est demandé.
4. Appuyez sur **NVDA+Shift+Q** pour vérifier un ISSN.

Pour le supprimer ultérieurement : **Menu NVDA → Outils → Boutique de modules complémentaires → Modules complémentaires installés → Academic Qualis → Supprimer**.

## 4. Commandes et raccourcis clavier

| Raccourci | Catégorie | Action |
|---|---|---|
| **NVDA+Shift+Q** | Academic Qualis | Vérifie l'ISSN présent dans le presse-papiers. **Appui simple :** annonce la strate et la période les plus récentes. **Double appui :** ouvre le rapport d'historique Qualis Capes. **Troisième appui ou plus :** ignoré (aucune fenêtre supplémentaire). |

Vous pouvez personnaliser ce geste à tout moment dans **Menu NVDA → Préférences → Gestes de commande → Academic Qualis**.

> **Astuce.** Le script est marqué comme « parler sur demande » : dans le mode de parole *sur demande* de NVDA (parole à la demande), appuyer sur **NVDA+Shift+Q** annonce tout de même le résultat, car la commande constitue une demande explicite de l'utilisateur.

## 5. Comment l'ISSN est lu

1. Copiez un texte contenant un ISSN — il n'est pas nécessaire que le texte ne contienne que l'ISSN. Par exemple, vous pouvez sélectionner la phrase complète `Publié dans Revista X, ISSN 0004-2749, vol. 13` et appuyer sur **Ctrl+C**.
2. Appuyez sur **NVDA+Shift+Q**.
3. Le module complémentaire extrait du texte le premier ISSN **valide** : il accepte les formats `1234-5678` (avec trait d'union) et `12345678` (sans trait d'union), sans tenir compte de la casse pour le chiffre de contrôle `X`.
4. L'ISSN est validé à l'aide de son **chiffre de contrôle** (ISO 3297). Les nombres qui ne sont pas un véritable ISSN — un code postal, une date comme `20260708`, un numéro de téléphone — sont ignorés et la recherche se poursuit dans le texte.
5. Ce n'est qu'après validation que la revue est recherchée dans la base de données intégrée.

> **Remarque.** Si plusieurs ISSN apparaissent dans le texte copié, le premier qui est valide est utilisé. Pour un autre, copiez uniquement cet ISSN ou ajustez la sélection.

## 6. Utilisation étape par étape

### 6.1 Appui simple — strate rapide

1. Copiez un ISSN, par exemple `0004-2749`.
2. Appuyez une fois sur **NVDA+Shift+Q**.
3. NVDA annonce : `Qualis A4 (2021-2024), Arquivos Brasileiros de Oftalmologia (Impresso)`.

L'annonce inclut toujours la période d'évaluation, afin qu'une revue dont la dernière évaluation est antérieure au quadriennat en cours ne soit pas confondue avec une revue évaluée actuellement.

### 6.2 Double appui — rapport d'historique complet

1. Avec le même ISSN toujours dans le presse-papiers, appuyez de nouveau (rapidement) sur **NVDA+Shift+Q**.
2. NVDA ouvre le rapport **Historique Qualis Capes** en mode navigation HTML, contenant :

- le **titre de la revue** ;
- l'**ISSN** ;
- les **domaines d'évaluation** — lorsqu'une revue relève de plusieurs domaines, ils sont tous répertoriés (jusqu'à 50 ; par exemple, *Arquivos Brasileiros de Oftalmologia* apparaît dans 20 domaines) ;
- l'**historique des évaluations**, à raison d'une ligne par période trouvée : `2010-2012: B1`, `2021-2024: A4`.

3. Parcourez le rapport avec les touches habituelles du mode navigation de NVDA : **H** pour les titres, **K** pour les liens, les flèches pour lire ligne par ligne. Le rapport comporte un bouton **Fermer** et un bouton **Copier** (pour copier le texte dans le presse-papiers).
4. Appuyez sur **Enter** sur le bouton Fermer (ou sur **Escape**) pour revenir.

### 6.3 Signification des périodes

La base de données intégrée couvre quatre périodes d'évaluation :

| Période | Couverture |
|---|---|
| 2010-2012 | Partielle (seule une partie des revues apparaît) |
| 2013-2016 | Partielle |
| 2017-2020 | Partielle |
| 2021-2024 | Évaluation complète (toutes les revues) |

Lorsque la revue n'a pas d'évaluation pour la période la plus récente, l'appui simple indique tout de même la dernière période trouvée, clairement datée — par exemple `Qualis B4 (2010-2012), ...`.

> **Astuce.** Pour comparer deux revues, copiez le premier ISSN, appuyez sur **NVDA+Shift+Q**, puis copiez le second ISSN et appuyez de nouveau. Si le second appui suit trop rapidement le premier, le module complémentaire l'interprète comme un double appui et ouvre le rapport de la première revue ; copiez le nouvel ISSN (Ctrl+C) entre les deux appuis — cela réinitialise la séquence.

### 6.4 Lecture du résultat dans d'autres situations

| Ce qui se passe | Ce que vous entendez |
|---|---|
| Le presse-papiers ne contient aucun texte ou ne peut pas être lu | `Presse-papiers vide ou format invalide.` |
| Le texte ne contient aucun ISSN avec un chiffre de contrôle valide | `Aucun ISSN valide trouvé dans le presse-papiers.` |
| ISSN valide mais absent de la base de données | `ISSN 0000-0000 introuvable dans la base de données Qualis.` |
| Revue trouvée | `Qualis <strate> (<période>), <titre>` |
| L'index de la base de données ne peut pas être lu | `Échec de la lecture de la base de données.` (détails dans le journal de NVDA) |

## 7. Conseils pour les utilisateurs aveugles et malvoyants

- Le résultat est annoncé par la synthèse vocale de NVDA ; il fonctionne donc avec n'importe quel synthétiseur et à n'importe quel débit vocal.
- Le rapport du double appui est une fenêtre HTML navigable native de NVDA : il respecte vos paramètres NVDA (niveau de ponctuation, mode navigation, lecture des liens).
- Dans le rapport, le bouton **Copier** copie l'intégralité du texte afin que vous puissiez le coller dans un courriel, un rapport ou un tableur.
- Rien n'est enregistré : le module complémentaire ne conserve aucun historique de vos requêtes et n'écrit aucun fichier.

## 8. Configuration

Il n'y a pas de panneau de paramètres : le module complémentaire ne comporte aucune option à configurer. Le raccourci peut être modifié dans **Menu NVDA → Préférences → Gestes de commande → Academic Qualis**.

## 9. Dépannage

- **« Presse-papiers vide ou format invalide »** — le presse-papiers ne contient pas de texte ou une autre application le verrouille. Copiez de nouveau l'ISSN et réessayez.
- **« Aucun ISSN valide trouvé dans le presse-papiers »** — vérifiez que le texte copié contient bien un ISSN ; le chiffre de contrôle doit être exact (le dernier caractère, qui peut être `X`). Exemple d'ISSN valide : `0004-2749`.
- **« ISSN ... introuvable dans la base de données Qualis »** — la revue n'est pas évaluée dans Qualis (ou son ISSN a changé). Vérifiez l'ISSN imprimé par la revue ou sur la page de la CAPES/Plataforma Sucupira.
- **« Échec de la lecture de la base de données »** — le fichier de données du module complémentaire est endommagé ; réinstallez le module complémentaire. Les détails apparaissent dans le journal de NVDA (**Menu NVDA → Outils → Afficher le journal**).
- **Le module complémentaire ne dit rien** — vérifiez le geste dans **Gestes de commande** et assurez-vous que le module complémentaire est activé dans **Boutique de modules complémentaires → Modules complémentaires installés**.

## 10. Historique des versions

### 1.0.0

- Version initiale.
- Requête Qualis Capes par ISSN, avec validation du chiffre de contrôle selon ISO 3297.
- Appui simple pour la strate la plus récente (avec la période d'évaluation), double appui pour le rapport d'historique complet.
- Base de données Qualis 2010-2024 intégrée (2021-2024 complète), avec la liste des domaines d'évaluation par revue.
- Interface et manuel traduits en 17 langues.

## 11. Confidentialité

Le module complémentaire fonctionne entièrement hors ligne : il lit uniquement le texte du presse-papiers que vous avez copié et la base de données locale fournie avec le paquet. Il ne se connecte pas à Internet, n'envoie aucune donnée et n'écrit aucun fichier.

## 12. Licence

GPL v2 — même licence que NVDA.

## 13. Crédits

- Auteur : Melhym Quemel — <mpquemel@gmail.com>
- Données : CAPES / Plataforma Sucupira.
