# De quelles sources vient cette image de compilation ?

Une étiquette Docker peut désigner des images différentes au fil du temps. Pour diagnostiquer une différence entre deux compilations, je veux savoir quelle image j’ai utilisée et de quelles sources elle provient. J’ai appliqué cette démarche à KallistiOS (KOS), un environnement de développement pour la Sega Dreamcast. Le problème se pose pour toute chaîne de compilation conteneurisée.

## Ma contribution : rendre la provenance consultable

Dans [la chaîne de build KOS](https://github.com/maishuji/dreamcast-kos-docker/tree/a2dc8dc6), j’ai travaillé sur la capture des révisions de KOS et de ses dépendances et sur la restitution de ces preuves. Le choix important : intégrer les observations à un manifeste dans l’image, puis relire ce manifeste à partir de **l’identifiant de l’image produite** plutôt que rechercher a posteriori ce que désigne son tag.

Le [contrat des métadonnées](https://github.com/maishuji/dreamcast-kos-docker/blob/a2dc8dc6/docs/build-metadata.md) distingue la référence demandée, le commit observé et l’état des sources. Un état `dirty` signifie que le commit seul ne décrit pas l’intégralité de l’arbre. Les [tests de provenance](https://github.com/maishuji/dreamcast-kos-docker/blob/a2dc8dc6/tests/test_provenance.py) vérifient notamment qu’un état inconnu n’est pas transformé en révision certaine.

## Preuve : lire le manifeste et compiler dans la même image

Le contrôle a utilisé une image de test déjà présente localement : `sha256:b48bc3d701f046851692c600d21927fc0e5fd558d34524fa332bd673f14a8025`. Extrait du manifeste embarqué, schéma `1` ; les SHA sont abrégés :

| Source | Commit observé | État |
| --- | --- | --- |
| KallistiOS | `caf8fbfa` | `clean` |
| kos-ports | `3f5aa658` | `dirty` |
| GLdc | `a1cd80a8` | `dirty` |

Dans le même conteneur jetable sans réseau, la commande `sh-elf-gcc -dumpmachine` a renvoyé `sh-elf`. La cible `clean all` de l’exemple KOS `hello` a compilé et lié `hello.elf`. `sh-elf-readelf -h` a confirmé un fichier exécutable ELF 32 bits pour Renesas / SuperH SH.

Pour refaire ce contrôle avec une image KOS déjà disponible, remplacer `IMAGE_ID` par son identifiant Docker local :

```sh
docker run --rm --pull never --network none --entrypoint /bin/bash IMAGE_ID -c '
  set -e
  cat /usr/local/share/dcdocker/sources.json
  source /opt/toolchains/dc/kos/environ.sh
  sh-elf-gcc -dumpmachine
  make -C /opt/toolchains/dc/kos/examples/dreamcast/hello clean all
  sh-elf-readelf -h /opt/toolchains/dc/kos/examples/dreamcast/hello/hello.elf
'
```

## Ce que cette preuve ne couvre pas

La révision publique liée documente le mécanisme ; l’image locale n’a pas été reconstruite à partir de cette révision et son lien avec elle n’a pas été attesté. Le manifeste rend l’origine et les écarts observés plus faciles à examiner, mais ne détaille pas toutes les modifications d’un arbre `dirty`. Il n’y a eu ni comparaison de deux builds bit à bit, ni exécution sur console ou en émulateur. Le résultat démontré : une image identifiée fournit un manifeste lisible et permet de produire un exécutable pour la cible attendue.
