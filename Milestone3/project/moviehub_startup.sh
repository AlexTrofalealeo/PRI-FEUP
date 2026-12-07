#!/bin/bash

# Remove Docker If Exists
echo -e "\n\033[1;33m > Removing existing Docker container if it exists...\033[0m\n"
docker rm moviehub

# Create Docker
echo -e "\n\033[1;33m > Creating a new Docker container for Solr...\033[0m\n"
docker run -p 8983:8983 --name moviehub -v ${PWD}/data:/data -d solr:9.4  

# Wait for Solr to start up
sleep 1

# Create Collection (core)
echo -e "\n\033[1;33m > Creating Solr collection (core) named 'movies'...\033[0m\n"
docker exec moviehub bin/solr create -c movies  

# Add Schema
echo -e "\n\033[1;33m > Adding schema to the 'movies' collection...\033[0m\n"
docker exec moviehub curl -X POST -H 'Content-type:application/json' --data-binary "@/data/semantic_schema.json" http://localhost:8983/solr/movies/schema

# Populate Collection
echo -e "\n\033[1;33m > Populating the 'movies' collection with data from semantic_movies.json...\033[0m\n"
docker exec moviehub bin/post -c movies /data/semantic_movies.json  

# Create Collection (core)
echo -e "\n\033[1;33m > Creating Solr collection (core) named 'boosted'...\033[0m\n"
docker exec moviehub bin/solr create -c boosted  

# Add Schema
echo -e "\n\033[1;33m > Adding schema to the 'boosted' collection...\033[0m\n"
docker exec moviehub curl -X POST -H 'Content-type:application/json' --data-binary "@/data/boosted_schema.json" http://localhost:8983/solr/boosted/schema

# Populate Collection
echo -e "\n\033[1;33m > Populating the 'boosted' collection with data from movies.json...\033[0m\n"
docker exec moviehub bin/post -c boosted /data/movies.json  

# Create Collection (core)
echo -e "\n\033[1;33m > Creating Solr collection (core) named 'simple'...\033[0m\n"
docker exec moviehub bin/solr create -c simple  

# Populate Collection
echo -e "\n\033[1;33m > Populating the 'simple' collection with data from movies.json...\033[0m\n"
docker exec moviehub bin/post -c simple /data/movies.json  

echo -e "\n\033[0;32m > MovieHub Semantic Solr setup is complete!\033[0m\n"
