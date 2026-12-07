#!/bin/bash

# Remove Docker If Exists
echo -e "\n\033[1;33m > Removing existing Docker container if it exists...\033[0m\n"
docker rm moviehub_solr

# Create Docker
echo -e "\n\033[1;33m > Creating a new Docker container for Solr...\033[0m\n"
docker run -p 8983:8983 --name moviehub_solr -v ${PWD}/data:/data -d solr:9  

# Wait for Solr to start up
sleep 1

# Create Collection (core)
echo -e "\n\033[1;33m > Creating Solr collection (core) named 'movies'...\033[0m\n"
docker exec moviehub_solr bin/solr create -c movies  

# Add Schema
echo -e "\n\033[1;33m > Adding schema to the 'movies' collection...\033[0m\n"
docker exec moviehub_solr curl -X POST -H 'Content-type:application/json' --data-binary "@/data/boosted_schema.json" http://localhost:8983/solr/movies/schema

# Populate Collection
echo -e "\n\033[1;33m > Populating the 'movies' collection with data from movies.json...\033[0m\n"
docker exec moviehub_solr bin/post -c movies /data/movies.json  

# Create Collection (core) for Simple Schema
echo -e "\n\033[1;33m > Creating Solr collection (core) named 'movies_simple'...\033[0m\n"
docker exec moviehub_solr bin/solr create -c movies_simple  

# Add Schema
#echo -e "\n\033[1;33m > Adding schema to the 'movies_simple' collection...\033[0m\n"
#docker exec moviehub_solr curl -X POST -H 'Content-type:application/json' --data-binary "@/data/simple_schema.json" http://localhost:8983/solr/movies_simple/schema

# Populate Collection
echo -e "\n\033[1;33m > Populating the 'movies_simple' collection with data from movies.json...\033[0m\n"
docker exec moviehub_solr bin/post -c movies_simple /data/movies.json  

echo -e "\n\033[0;32m > MovieHub Solr setup is complete!\033[0m\n"
