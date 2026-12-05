# Dépannage

## Le bouton OK reste grisé

Vérifiez que :

- la source est valide : un téléphone a été parcouru, ou le dossier choisi est le dossier de données
  d'OsmAnd ;
- le dossier de destination existe ;
- au moins une trace est sélectionnée, ou une des cases **Favoris**, **Itinéraire**,
  **Notes audiovisuelles** est cochée.

## Aucun téléphone n'est trouvé

- Vérifiez le câble USB, déverrouillez le téléphone et choisissez **Transfert de fichiers** dans la
  notification USB.
- Cliquez sur **↻** pour actualiser la liste. Débrancher et rebrancher le téléphone aide souvent.
- Désactivez le débogage USB (ADB) sur le téléphone.
- Linux : vérifiez que le service MTP de votre bureau est installé (voir [Installation](install.md)).
- Windows : vérifiez que le téléphone apparaît dans l'Explorateur de fichiers ; le journal de QGIS
  (onglet *OsmAnd bridge*) donne la cause d'une erreur d'accès.
- macOS : vérifiez que MacDroid est installé et voit le téléphone.

## Les fichiers OsmAnd ne sont pas trouvés sur le téléphone

L'extension ne retient que les dossiers qui contiennent `itinerary.gpx` ; lancez OsmAnd une fois sur le
téléphone pour qu'il le crée. Si OsmAnd utilise un dossier de stockage personnalisé, ou si la recherche
échoue encore, copiez le dossier de données d'OsmAnd sur votre ordinateur et utilisez
**un répertoire local**.

## Plusieurs dossiers OsmAnd sont proposés

Cela arrive après un changement de dossier de stockage dans OsmAnd, ou avec OsmAnd et OsmAnd+
installés. La date affichée est la dernière utilisation du dossier par OsmAnd : le plus récent est en
général le bon.

## QGIS semble figé pendant la copie

Les copies MTP sont lentes, surtout avec des vidéos. Attendez la fin. Si QGIS plante, copiez le dossier
OsmAnd avec votre gestionnaire de fichiers et utilisez **un répertoire local**.

## Un fichier n'a pas pu être importé

L'import continue avec les autres fichiers et liste les échecs à la fin. La cause est écrite dans le
journal de QGIS : **Vue → Panneaux → Journal des messages**, onglet *OsmAnd bridge*. Merci de le joindre
à votre [signalement de bug](https://github.com/sylsta/OsmAnd_bridge/issues).

## Une note AV manque

Les notes prises sans position GPS n'ont pas de position dans leur nom de fichier et ne sont pas
importées : elles sont listées dans un avertissement à la fin de l'import.

## L'aperçu des photos ne s'affiche pas

Activez les info-bulles (**Vue → Afficher les info-bulles**) et vérifiez que la photo est toujours dans
le sous-dossier `avnotes/` du dossier de destination : le champ `full_path` donne son emplacement
attendu.

## Messages masqués

**Extensions → OsmAnd bridge → Réinitialiser les paramètres sauvegardés** réaffiche les messages que
vous avez masqués.

## Compatibilité

| | Linux | Windows | macOS |
|---|---|---|---|
| QGIS 3.22 – 3.x | ✅ | ✅ | ✅ (MacDroid) |
| QGIS 4.x | ✅ | ✅ | ✅ (MacDroid) |

OsmAnd et OsmAnd+ sur Android sont pris en charge ; iOS ne l'est pas.
