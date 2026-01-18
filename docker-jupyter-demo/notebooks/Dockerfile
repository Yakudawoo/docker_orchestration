# Dockerfile pour une application Python simple
# le Dockerfile définit comment construire une image
# Dockerfile case sensitive, pas dockerfile ni DOCKERFILE!

# 1) Image officielle Python
#FROM python:3.10-slim
FROM continuumio/anaconda3

# 1.1) Installer docker.io + dépendances
SHELL ["/bin/bash", "-c"] 
# forcer conda à utiliser bash

# Installer dépendances minimales
RUN apt-get update && \
    apt-get install -y curl tar && \
    apt-get clean

# Télécharger Docker CLI ARM64
RUN curl -fsSL https://download.docker.com/linux/static/stable/aarch64/docker-26.1.4.tgz -o docker.tgz && \
    tar xzvf docker.tgz && \
    mv docker/* /usr/bin/ && \
    rm -rf docker docker.tgz

# (Optionnel mais recommandé) — installer utilitaires pour le dev
RUN apt-get update && \
    apt-get install -y git nano vim && \
    apt-get clean

# 1.2) Installer Jupyter


RUN conda install -y jupyter

# 2) Création d'un dossier dans le conteneur
WORKDIR /app
# convention universelle /app pour les applications


# 3) Copier les fichiers dans le conteneur
# ne jamais faire de COPY .. sans .dockerignore car cela copie aussi les fichiers cachés
# et peut poser des problèmes (ex: .git, .env, __pycache__, malware etc.)
# alourdit inutilement la taille de l'image
# surface d'attaque largement augmentée
# attaque locale -> attaque des conteneurs
COPY . .

# 4) Installation des dépendances fichier requirements 
# requis pour un environnement complet avec gestion
# standardisée des paquets, dépendances, versions, etc.
RUN if [ -f requirements.txt ]; then pip install --no-cache-dir -r requirements.txt; fi

# Par défaut, Docker exécute l’image avec l’utilisateur root.
# Il faut créer un utilisateur non privilégié.

# RUN adduser:adduser 


# Créer un utilisateur non-root avec UID/GID 1001
RUN adduser --uid 1001 --disabled-password --gecos "" appuser


# Fix permissions for the models directory during build
RUN mkdir -p /app/models && chown -R 1001:1001 /app/models

# Changer les permissions
RUN chown -R 1001:1001 /app

# Passer à l'utilisateur non-root
# USER 1001

# 5) Commande exécutée par défaut
# CMD ["python", "dafs_ft_16.py"]
# CMD ["bash", "-c", "echo 'Lancement...' && python dafs_ft_16.py"]


# Ensure docker client is visible to Jupyter
ENV PATH="/usr/bin:/usr/local/bin:${PATH}"

# Jupyter will start in /opt/notebooks
WORKDIR /opt/notebooks
# User root nécessaire pour docker.sock
USER root

CMD ["bash", "-c", "jupyter notebook --notebook-dir=/opt/notebooks --ip=0.0.0.0 --no-browser --allow-root"]


#Un conteneur flexible qui exécute une commande par défaut
# mais réversible par exemple avec 
# docker run -it myimage(dafs_ft_16) bash
# docker run -it myimage python dafs_ft_16_jj.py
# docker run -it myimage ls /app

# docker run -it myimage python 01_pandas_basics.ipynb NON
# notebook non supporté nativement, nécessite nbconvert :
# jupyter nbconvert --to script 01_pandas_basics.ipynb
# qui génère 01_pandas_basics.py










# sinon utiliser entrypoint si ce script
# doit toujours être exécuté
# ENTRYPOINT ["python", "dafs_ft_16.py"] 
# 

