#!/bin/bash

# Delete Collection
echo -e "\n\033[1;33m  ----------> Removing existing Collection if it exists...\033[0m\n"
docker exec moviehub_solr bin/solr delete -c movies   

# Create Collection (core)
echo -e "\n\033[1;33m  ----------> Creating Solr collection (core) named 'movies'...\033[0m\n"
docker exec moviehub_solr bin/solr create -c movies  

# Add Schema
echo -e "\n\033[1;33m  ----------> Adding schema to the 'movies' collection...\033[0m\n"
docker exec moviehub_solr curl -X POST -H 'Content-type:application/json' --data-binary "@/data/boosted_schema.json" http://localhost:8983/solr/movies/schema

# Populate Collection
echo -e "\n\033[1;33m  ----------> Populating the 'movies' collection with data from movies.json...\033[0m\n"
docker exec moviehub_solr bin/post -c movies /data/movies.json  

echo -e "\n\033[0;32m  ----------> MovieHub Solr schema is updated!\033[0m\n"

