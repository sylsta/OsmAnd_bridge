# Installation

## Prérequis

| Logiciel | Version |
|---|---|
| QGIS | 3.22 ou suivante (Qt5), ou QGIS 4 (Qt6) |
| OsmAnd | OsmAnd ou OsmAnd+ sur Android |
| Système | Linux, Windows ou macOS |

## Installer l'extension

1. Dans QGIS, ouvrez **Extensions → Installer/Gérer les extensions…**.
2. Dans l'onglet **Toutes**, recherchez **OsmAnd bridge**.
3. Cliquez sur **Installer l'extension**.

L'extension ajoute une icône OsmAnd à la barre d'outils et une entrée **OsmAnd bridge** au menu
**Extensions**.

## Connecter le téléphone

Importer depuis un dossier copié sur votre ordinateur ne demande rien de plus. Pour lire les données
directement sur le téléphone branché en USB (protocole MTP), vérifiez ce dont votre système a besoin :

=== "Linux"

    L'extension utilise le service MTP de votre environnement de bureau, détecté automatiquement :

    - **KDE Plasma** : KIO (`kioclient5`), installé avec Plasma ;
    - **GNOME, Xfce, Cinnamon…** : gvfs (`gio`), avec le module MTP de gvfs (paquet `gvfs-backends`
      sous Debian et Ubuntu, `gvfs-mtp` sous Fedora et Arch).

    La copie depuis le téléphone est lente en MTP : comptez plusieurs minutes pour beaucoup de données.

=== "Windows"

    L'extension utilise l'API Windows Portable Devices via le paquet Python **comtypes**.

    Si comtypes manque, l'extension propose de l'installer à l'ouverture de la fenêtre d'import.
    Redémarrez ensuite QGIS. Si l'installation automatique échoue, ouvrez **OSGeo4W Shell** et lancez :

    ```
    pip install comtypes
    ```

=== "macOS"

    Installez [MacDroid](https://www.macdroid.app/fr/) (la version gratuite suffit). MacDroid monte le
    téléphone comme un disque : l'extension lit alors les fichiers directement, sans les copier.
    L'extension lance MacDroid si besoin.

Sur le téléphone :

- déverrouillez l'écran ;
- dans la notification USB, choisissez **Transfert de fichiers** (MTP) ;
- si le débogage USB (ADB) est activé et que le téléphone n'est pas trouvé, désactivez-le.

## Mises à jour et désinstallation

Les mises à jour sont proposées par le gestionnaire d'extensions de QGIS. Pour retirer l'extension,
utilisez **Désinstaller l'extension** dans la même fenêtre. Les réglages de l'extension sont conservés
dans votre profil QGIS ; utilisez [Réinitialiser les paramètres sauvegardés](usage/settings.md) pour les effacer.
